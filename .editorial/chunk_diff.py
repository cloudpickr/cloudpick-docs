#!/usr/bin/env python3
"""
청크 분할 리뷰용 diff 분할기(신뢰된 base 코드, 순수 함수 — 네트워크·실행 없음).

5에이전트 의결(2026-12, 안건 F) 조건 2·9:
  - 입력은 절단하지 않은 정규 diff(근거 패킷 patch는 자리표시로 대체, 안건 A 유지).
  - 분할 경계는 '신뢰된 파일 목록(trusted_files)'으로만 정한다. diff 본문에 든
    '--- <경로>' / 'diff --git' 위조로 파일 경계를 만들 수 없다: segment 헤더가 신뢰 목록과
    개수·순서까지 정확히 일치하지 않으면 분할하지 않고 ChunkError(fail-closed).
  - hunk 경계는 '@@' 로 시작하는 줄이다. patch 본문 줄은 항상 ' ', '+', '-', '\\' 로 시작하므로
    본문이 hunk 경계를 위조할 수 없다.
  - fail-closed(ChunkError): '(no textual patch)'/바이너리, 8,000자를 넘는 단일 라인,
    청크 한도를 넘는 단일 hunk, 토큰 한도를 넘는 단일 hunk/기본 프롬프트, 청크 수 상한 초과.

재조립 불변식: plan.reassemble() == 정규 diff(패킷 자리표시 적용, 절단 없음).
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from typing import Callable

MAX_LINE_CHARS = 8_000
_NO_PATCH = "(no textual patch)"
_BINARY_MARKERS = ("Binary files ", "GIT binary patch")


class ChunkError(Exception):
    """분할 불가/거부. 호출부는 verdict 'error'(비승인)로 변환한다."""


@dataclass
class ChunkPlan:
    headers: list[str]                       # 파일별 헤더 줄('--- path\n' 포함 개행)
    paths: list[str]
    skip_integration: set[int] = field(default_factory=set)  # 패킷 자리표시 파일
    # chunks[i] = [(file_index, [unit 텍스트...]), ...]  (파일 순서·hunk 순서 보존)
    chunks: list[list[tuple[int, list[str]]]] = field(default_factory=list)

    def render_chunk(self, i: int) -> str:
        return "\n".join(self.headers[fi] + "".join(units) for fi, units in self.chunks[i])

    def reassemble(self) -> str:
        per_file: dict[int, list[str]] = {}
        for chunk in self.chunks:
            for fi, units in chunk:
                per_file.setdefault(fi, []).extend(units)
        return "\n".join(self.headers[fi] + "".join(per_file.get(fi, []))
                         for fi in range(len(self.headers)))

    def boundary_hash(self) -> str:
        """청크 경계 해시(캐시 키용): 파일·hunk 순서와 내용 해시를 모두 반영."""
        material = [[[fi, [hashlib.sha256(u.encode("utf-8")).hexdigest() for u in units]]
                     for fi, units in chunk] for chunk in self.chunks]
        return hashlib.sha256(json.dumps(material, separators=(",", ":")).encode()).hexdigest()

    def changed_excerpts(self) -> dict[int, dict]:
        """파일별 변경 발췌(통합 패스 입력). 추가 줄('+')은 전문, 삭제 줄('-')은 개수만 담아
        절단 없이 입력 크기를 줄인다. 패킷 자리표시 파일은 제외."""
        out: dict[int, dict] = {}
        for chunk in self.chunks:
            for fi, units in chunk:
                if fi in self.skip_integration:
                    continue
                ent = out.setdefault(fi, {"added": [], "removed_lines": 0})
                for u in units:
                    for ln in u.splitlines():
                        if ln.startswith("+"):
                            ent["added"].append(ln[1:])
                        elif ln.startswith("-"):
                            ent["removed_lines"] += 1
        return out


def split_units(seg: str) -> tuple[str, list[str]]:
    """segment를 (헤더 줄, hunk 단위 목록)으로 나눈다. 헤더+''.join(units) == seg."""
    lines = seg.splitlines(keepends=True)
    header = lines[0] if lines else ""
    body = lines[1:]
    starts = [i for i, ln in enumerate(body) if ln.startswith("@@")]
    if not body:
        return header, [""]
    if not starts:
        return header, ["".join(body)]
    units = []
    for k, s in enumerate(starts):
        begin = 0 if k == 0 else s  # 첫 hunk 앞 prelude는 첫 hunk에 포함
        end = starts[k + 1] if k + 1 < len(starts) else len(body)
        units.append("".join(body[begin:end]))
    return header, units


def build_plan(diff_text: str, *, trusted_files: list[str] | None,
               packet_path: str | None, packet_path_re, packet_placeholder: str,
               max_total: int, max_per_file: int, max_chunks: int,
               fits: Callable[[str], bool]) -> ChunkPlan:
    """정규 diff를 청크로 분할. 실패는 모두 ChunkError(fail-closed)."""
    if not trusted_files:
        raise ChunkError("trusted file list missing — cannot verify file boundaries")
    segments = diff_text.split("\n--- ")
    if len(segments) != len(trusted_files):
        raise ChunkError("diff file headers do not match trusted file list "
                         "(forged header or injected boundary suspected)")
    canon: list[str] = []
    for i, seg in enumerate(segments):
        canon.append(seg if i == 0 else "--- " + seg)
    for i, seg in enumerate(canon):
        if seg.split("\n", 1)[0] != f"--- {trusted_files[i]}":
            raise ChunkError("diff file headers do not match trusted file list "
                             "(forged header or injected boundary suspected)")

    packet_index = None
    if (packet_path and packet_path_re.fullmatch(packet_path)
            and trusted_files.count(packet_path) == 1):
        packet_index = trusted_files.index(packet_path)

    plan = ChunkPlan(headers=[], paths=list(trusted_files))
    file_units: list[list[str]] = []
    for i, seg in enumerate(canon):
        if i == packet_index:
            seg = f"--- {packet_path}\n{packet_placeholder}"
            plan.skip_integration.add(i)
        else:
            body = seg.split("\n", 1)[1] if "\n" in seg else ""
            if body.strip() == _NO_PATCH:
                raise ChunkError(f"no textual patch (binary/too large) for {trusted_files[i]}")
            if any(ln.startswith(_BINARY_MARKERS) for ln in body.splitlines()):
                raise ChunkError(f"binary patch for {trusted_files[i]}")
        if any(len(ln) > MAX_LINE_CHARS for ln in seg.splitlines()):
            raise ChunkError(f"single line exceeds {MAX_LINE_CHARS} chars in {trusted_files[i]}")
        header, units = split_units(seg)
        plan.headers.append(header)
        file_units.append(units)
        for u in units:
            if len(header) + len(u) > max_per_file:
                raise ChunkError(f"single hunk exceeds chunk limit ({max_per_file} chars) "
                                 f"in {trusted_files[i]}")

    def render(chunk):
        return "\n".join(plan.headers[fi] + "".join(us) for fi, us in chunk)

    def ok(chunk) -> bool:
        text = render(chunk)
        if len(text) > max_total:
            return False
        for fi, us in chunk:
            if len(plan.headers[fi]) + sum(len(u) for u in us) > max_per_file:
                return False
        return fits(text)

    current: list[tuple[int, list[str]]] = []
    for fi, units in enumerate(file_units):
        for u in units:
            # 현재 청크에 이 hunk를 붙여 본다.
            if current and current[-1][0] == fi:
                trial = current[:-1] + [(fi, current[-1][1] + [u])]
            else:
                trial = current + [(fi, [u])]
            if ok(trial):
                current = trial
                continue
            if not current:
                raise ChunkError(f"single hunk exceeds per-call token/char limit in "
                                 f"{trusted_files[fi]} (or base prompt alone is too large)")
            plan.chunks.append(current)
            if len(plan.chunks) >= max_chunks:
                # 이미 max_chunks개가 찼고 더 남아 있음 → 7개 이상 필요.
                raise ChunkError(f"diff needs more than {max_chunks} chunks — "
                                 "split the PR (no review performed)")
            current = [(fi, [u])]
            if not ok(current):
                raise ChunkError(f"single hunk exceeds per-call token/char limit in "
                                 f"{trusted_files[fi]}")
    if current:
        plan.chunks.append(current)
    if len(plan.chunks) > max_chunks:
        raise ChunkError(f"diff needs more than {max_chunks} chunks — split the PR")
    # 불변식 자기검증: 재조립이 정규 diff와 일치해야 한다.
    expected = "\n".join(h + "".join(us) for h, us in zip(plan.headers, file_units))
    if plan.reassemble() != expected:
        raise ChunkError("internal: chunk reassembly mismatch")
    return plan


_LOCALE_RE = re.compile(r"^src/content/docs/(ko|en|ja)/(.+)$")


def group_by_locale(plan: ChunkPlan) -> dict:
    """통합 패스 입력: 로케일 무관 상대경로별로 ko/en/ja 변경 발췌를 묶는다."""
    grouped: dict[str, dict[str, dict]] = {}
    other: dict[str, dict] = {}
    for fi, ent in plan.changed_excerpts().items():
        path = plan.paths[fi]
        m = _LOCALE_RE.match(path)
        if m:
            grouped.setdefault(m.group(2), {})[m.group(1)] = ent
        else:
            other[path] = ent
    return {"by_doc": grouped, "other_files": other}
