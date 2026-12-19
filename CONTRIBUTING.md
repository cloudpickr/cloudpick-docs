# 기여 가이드

CloudPick에 기여해 주셔서 감사합니다. 이 문서는 문서 작성 시 따라야 할 구조와 패턴을 안내합니다.

## 기여 전 확인

- 기존 문서의 구조와 톤을 우선합니다. 새 형식을 만들기보다 가까운 주제의 문서를 참고합니다.
- 기술 사실은 벤더 공식 문서, 표준 문서, 신뢰할 수 있는 재단 문서를 근거로 합니다.
- 가격, 리전, SLA, Preview/GA 여부처럼 바뀌기 쉬운 정보는 최신 공식 문서를 확인한 뒤 작성합니다.
- 문서 수정 범위를 작게 유지합니다.

## 콘텐츠 원본 (SOT)

- **`src/content/docs/ko/`가 원본**입니다. 한국어 문서를 먼저 작성·수정합니다.
- `en/`과 `ja/`는 번역본입니다. **ko에 있는 문서는 en·ja도 동일하게 완전 번역해 유지합니다.** ko 문서를 추가·수정하면 같은 PR에서 en·ja도 함께 갱신합니다.
- 3개 로케일의 파일 구조(파일명·디렉토리)는 항상 대칭을 유지합니다. ko에만 존재하고 en·ja에 없는 파일(또는 그 반대)이 생기지 않도록 합니다.

## 문서 구조 템플릿

모든 본문 문서는 가능하면 다음 순서를 따릅니다:

```
1. frontmatter (title, description)
2. 문서 기준 마커 (ko `> 문서 기준: 2026년 12월` / en `> Last reviewed: December 2026` / ja `> 文書基準: 2026年12月`)
3. ## 개요 (또는 'X란 무엇인가')
4. 본문 (벤더 비교, 핵심 개념 등)
5. ## 자주 하는 실수 — 해당되는 경우
6. ## 체크리스트 — 해당되는 경우
7. ## 관련 문서 (내부 링크)
8. ## 참고하기 (외부 공식 문서 링크)
```

**필수 항목:**
- frontmatter `title`과 `description`
- 문서 기준 마커 — ko: `> 문서 기준: 2026년 12월`, en: `> Last reviewed: December 2026`, ja: `> 文書基準: 2026年12月` (랜딩·웰컴 페이지 `index.mdx`·`introduction.mdx`는 예외)
- `## 참고하기`

## 개요 섹션 작성 가이드

- `## 개요`를 기본으로 하되, 독자의 흥미를 끌 수 있는 질문형 제목(예: `## FinOps란?`)도 허용합니다.
- 복잡한 개념은 **Mermaid 다이어그램**을 활용하여 시각적으로 설명하는 것을 권장합니다.

### Mermaid 다이어그램 스타일

- **방향:** 위→아래(`TD`) 또는 왼→오른(`LR`).
- **노드 형태:** 질문/분기는 `{}` (다이아몬드), 결과/선택지는 `[]` (사각형).
- **복잡도:** 노드 7–10개 이내로 유지합니다.
- **특수문자:** 노드 라벨에 슬래시(`/`), 괄호(`()`, `{}`)가 들어가면 반드시 따옴표로 감쌉니다. 예: `C["3. 모델 전략<br/>(Buy/Build/Train)"]`.
- **코드펜스:** 순수 백틱(```` ```mermaid ````)만 사용하고 이스케이프된 백틱(`` \` ``)은 쓰지 않습니다.
- CI(`docs-quality.yml`의 `mermaid-lint`)가 파서를 깨뜨리는 패턴을 자동으로 잡습니다. 로컬에서 `python3 scripts/lint-mermaid.py`(자동 수정은 `--fix`)로 미리 확인할 수 있습니다.

## 보조 정보 (Starlight Aside)

주의·참고·팁 등 보조 정보는 **원시 HTML이나 위첨자 각주(`¹`, `> ¹ ...`)가 아니라 Starlight 네이티브 aside 문법**으로 작성합니다. 표 셀에 각주 기호를 달아 표 밖에서 설명하는 방식 대신, 해당 제약·주의사항을 aside 블록으로 표 근처에 명시합니다.

```markdown
:::note
핵심 개념, 보충 설명
:::

:::caution
중요 경고, 안티패턴, 주의사항
:::

:::danger
즉각적 보안 위험, 데이터 손실 가능성
:::

:::tip
성공 패턴, 권장 사항
:::
```

## 접이식 블록 (`<details>`/`<summary>`) 금지

접이식 블록은 사용하지 않습니다. 딥링크(`#앵커`)로 진입 시 내용이 감춰지고, 페이지 내 검색(Pagefind)·스크린리더에서 콘텐츠가 누락되기 때문입니다. 상세 정보는 접지 말고 소제목(`###`/`####`)이나 표로 펼쳐서 항상 노출합니다. CI(`docs-quality.yml`의 `docs-consistency-lint`)가 `<details>`/`<summary>` 사용을 자동으로 잡습니다.

## 파일 확장자 (`.md` vs `.mdx`)

- JSX 컴포넌트(`<Tabs>`, `<Card>`, `<LinkCard>` 등)나 `import`가 실제로 필요한 문서만 `.mdx`로 작성합니다.
- 순수 마크다운 문서(위 aside 커스텀 문법 `:::` 포함)는 `.md`를 사용합니다. 컴포넌트를 쓰지 않는 문서를 `.mdx`로 두지 않습니다.

## 벤더 비교 표 작성 기준

- **열 순서:** AWS → Azure → Google Cloud → OCI (시장 점유율 순)
- **링크:** 서비스명 첫 등장 시 공식 문서 링크 포함
- **수치:** 변동성 높은 수치는 "공식 문서 참고" 또는 링크로 대체
- **공백:** 해당 벤더에 대응 서비스가 없으면 `—` 사용
- **중립성:** "최고", "가장 좋음" 같은 표현 금지

## 변동성 높은 정보 작성 기준

가격, 리전 수, SLA, 한도, 모델명, 토큰 단가 등은:
- 비교 판단에 필수적인 수치만 `문서 기준` 날짜와 함께 기재하되, 공식 출처 링크를 같은 행에 포함
- 그 외에는 "공식 가격 페이지를 확인하세요" 등 링크로 안내

## 문체와 용어

- 한글 주 표기, 첫 등장 시 영문 병기. 예: `가용영역(Availability Zone)`
- 벤더명과 서비스명은 공식 최신 명칭 사용. 예: `Microsoft Entra ID`
- 추측성 표현 배제. 불확실하면 "공식 문서에서 확인 필요"로 범위를 좁힘

## 물결표(~)와 취소선

마크다운(GFM)에서 반각 물결표 `~`(U+007E) 또는 `~~`가 짝을 이루면 그 사이가 **취소선**으로 렌더링됩니다. 무심코 쓰면 문구 전체가 취소선이 되는 오렌더링이 발생합니다.

- **범위 표기**에는 반각 `~`를 쓰지 마세요. 엔대시 `–`(U+2013)를 사용합니다. 예: `수 주–수 개월`, `90–365일`
- **일본어** 문서에서 범위·물결 표기는 전각 물결표 `～`(U+FF5E)를 사용합니다. 예: `数時間～12時間`
- **취소선이 정말 필요할 때만** `~~text~~`를 쓰고, 그 문구를 `scripts/lint-strikethrough.py`의 `ALLOWLIST`에 등록합니다.
- CI(`docs-quality.yml`의 `strikethrough-lint`)가 의도치 않은 취소선을 자동으로 잡습니다. 로컬에서 `python3 scripts/lint-strikethrough.py`로 미리 확인할 수 있습니다.

## 다국어·국가 가이드 (i18n)

### 번역 티어

| 티어 | 범위 | 기대 |
|------|------|------|
| Tier 1 — Global Core | 9개 도메인 + 용어집 | ko·en·ja 대칭 |
| Tier 2 — Country Guides | korea/ us/ eu/ japan/ singapore/ | 규제 레이어 |

### 번역 동기화 정책

- 기본 locale은 **ko**이며, **ko가 SOT(Source of Truth)**입니다.
- **ko에 존재하는 모든 문서는 en·ja도 동일 내용으로 완전 번역해 유지합니다.** 로케일 간 사실·날짜·구조가 어긋나지 않아야 합니다.
- ko 문서를 추가·수정하는 PR은 **같은 PR에서 en·ja 번역도 함께 반영**합니다. 번역을 즉시 완료하기 어려우면 후속 추적 이슈를 남기되, 로케일 간 사실이 모순되는 상태로 머지하지 않습니다.
- **빈 스텁 파일은 만들지 않습니다.** 번역이 필요하면 실제 내용으로 채웁니다.
- 번역 문체와 로케일별 섹션 명칭(`참고하기` / `References` / `参考資料` 등)은 로케일 관례를 따르되, 담고 있는 **정보는 3개 로케일이 동일**해야 합니다.

### 글로벌 ↔ 국가 레이어

- 글로벌 `governance/compliance.md`, `security/network-isolation.md` 등은 **개념·공통 패턴**.
- 국가 문서는 **규제 레이어**. 첫 문단에서 글로벌 문서를 링크합니다.
- 국가 index 페이지 title은 `[국가명] 개요` / `[Country] Overview` / `[国名]概要` 패턴을 따릅니다.

## 로컬 검증

커밋 전 아래를 모두 통과시킵니다. 이 검사들은 CI에서도 실행되며, 하나라도 실패하면 머지가 차단됩니다.

```bash
# 1) 빌드 + 내부 링크 검증 (starlight-links-validator)
#    깨진 내부 링크(상대·root-relative)나 누락 파일이 있으면 빌드 실패
npm run build

# 2) 문서 일관성 — 로케일 대칭성, 문서 기준 마커, 접이식(<details>) 금지
python3 scripts/lint-docs-consistency.py

# 3) 볼드 경계 깨짐 (** 뒤 구두점·CJK 밀착)
python3 scripts/lint-emphasis.py

# 4) Mermaid 다이어그램 파싱 안전성
python3 scripts/lint-mermaid.py

# 5) 물결표(~) 취소선 오렌더링
python3 scripts/lint-strikethrough.py
```

위 검사는 모두 차단(required)입니다. 이와 별개로 CI의 `editorial-advisory` 잡은 가독성·중복·
분류(`scripts/lint-readability.py`·`lint-duplication.py`·`lint-taxonomy.py`)를 warn-only(비차단)로
점검해 Step Summary에 노출합니다. 로컬에서도 같은 명령으로 미리 확인할 수 있습니다.

- **내부 링크**는 `npm run build`의 `starlight-links-validator`가 대상 존재 여부를 검증합니다(깨진 링크 시 빌드 실패). 상대경로(`../`) 표기 자체는 허용되며, 가리키는 대상이 없을 때만 실패합니다.
- **외부 링크**는 CI(`External Link Check`, lychee + 한국 도메인은 NCP 함수)가 담당합니다. 로컬에는 lychee가 없어도 되며, CI가 검사합니다.

### 상대 링크 깊이 함정 (문서 이동·분할 시 필수 확인)

`starlight-links-validator`가 통과해도 **브라우저에서는 404가 나는** 상대 링크가 있을 수 있습니다. 실제로 이 리포에서 두 차례 발생한 버그이므로 반드시 숙지하세요.

- **원인:** validator는 대체로 소스 파일 위치 기준으로 대상 존재를 확인하지만, 배포된 사이트는 `trailingSlash: 'always'`라 문서 URL이 디렉터리처럼(`/ko/ai/foo/`) 끝납니다. 브라우저는 이 URL 기준으로 상대경로를 풀기 때문에, 소스 기준과 한 단계 어긋나면 실제로 404가 납니다.
- **언제 터지나:** 문서를 **하위 디렉터리로 옮기거나 한 문서를 여러 문서로 분할**할 때. 깊이가 한 단계 깊어졌는데 기존 상대경로를 그대로 두면 전부 어긋납니다.
- **깊이 계산 기준(로케일 루트 = `/ko/` 기준):**
  - `src/content/docs/ko/ai/foo.md` → URL `/ko/ai/foo/`
    - 같은 `ai/`의 형제: `../bar/` → `/ko/ai/bar/`
    - 로케일 루트 하위(`mcp`, `glossary` 등): `../../mcp/` → `/ko/mcp/`
    - 다른 섹션(`security/…`): `../../security/…/`
  - `src/content/docs/ko/ai/foo/overview.md` → URL `/ko/ai/foo/overview/` (**한 단계 더 깊음**)
    - 같은 `foo/`의 형제: `../data/` → `/ko/ai/foo/data/`
    - 다른 `ai/` 문서(`gpu-infra/…`): `../../gpu-infra/…/`
    - 로케일 루트 하위(`mcp`): `../../../mcp/`
- **검증 방법:** `npm run build` 후 `dist`의 HTML에 박힌 상대경로를 **브라우저 기준으로 풀어 실제 `dist/.../index.html`이 있는지 대조**합니다. 예:
  ```bash
  # 특정 문서의 상대 링크가 실제 페이지로 연결되는지 확인
  python3 - <<'PY'
  from urllib.parse import urljoin, unquote
  import re, os
  base='/ko/ai/physical-ai/overview/'   # 검사할 문서 URL
  html=open('dist'+base+'index.html').read()
  for rel in sorted(set(re.findall(r'href="(\.\.?/[^"#]*)"', html))):
      t=unquote(urljoin(base, rel))
      print('OK ' if os.path.exists('dist'+t+'index.html') else 'MISS', rel, '->', t)
  PY
  ```
  `MISS`가 하나도 없어야 합니다.

## Deploy Preview는 필요할 때만 빌드

Netlify 무료 요금제는 월 300 빌드 분이며 한도를 넘으면 빌드가 차단됩니다. PR 검증(빌드·린트·링크 검사)은 GitHub Actions가 담당하므로 Deploy Preview는 기본적으로 건너뜁니다(`netlify.toml`의 `[context.deploy-preview]`).

- 미리보기가 필요하면 PR 브랜치의 마지막 커밋 메시지에 `[preview]`를 넣어 푸시합니다. 예: `git commit --allow-empty -m "미리보기 요청 [preview]"`. 푸시 이후 새 커밋이 생기면 다시 건너뛰므로, 필요할 때마다 `[preview]` 커밋을 추가합니다.
- 빌드 분을 쓰지 않는 방법: 로컬에서 `npm run build && npx netlify deploy --dir=dist --alias=preview-<이름>`으로 초안 배포를 올릴 수 있습니다(Netlify 빌드 분을 쓰지 않음). 이 경우 빌드 플러그인(`llms-full.txt` 제거)이 실행되지 않으므로 공개 전용 확인 용도로만 씁니다.
- 현재 사용량은 `netlify api getAccountBuildStatus --data '{"account_id":"<계정 ID>"}'`로 확인합니다.

## 외부 링크(참고하기) 관리

- `참고하기`의 외부 공식 링크는 매 커밋(push/PR)마다 CI(`External Link Check`, lychee)가 검사합니다. 한국 도메인(`.go.kr`, `.or.kr`, `.naver.com`, `.ntruss.com` 등)은 해외 CI IP에서 차단이 잦아 lychee에서 제외하고, 한국 리전 NCP 함수(`scripts/check-korean-links.mjs`)가 전담 검증합니다.
- **깨진 링크(404/410)가 발견되면 CI가 실패합니다. 발견 즉시 해당 링크를 제거하거나 유효한 공식 URL로 대체한 뒤 다시 커밋**합니다. 깨진 링크를 남긴 채 머지하지 않습니다.
- **리다이렉트(301/302/307/308)는 유효로 허용**되지만(lychee는 리다이렉트를 따라가 최종 200이면 통과), **실제 페이지가 이전된 경우 최종 URL로 갱신**합니다. 갱신 시 아래 두 가지는 **벗겨냅니다**:
  - **로케일 세그먼트**(`/en-us/`, `/ko-kr/` 등)는 원본 링크에 없었다면 넣지 않습니다. 벤더(Microsoft·Oracle 등)는 로케일 없는 URL에 대해 Accept-Language로 로케일을 자동 결정하는데, `/en-us/`를 하드코딩하면 ko/ja 독자에게도 영어가 강제됩니다. 따라서 로케일만 추가하는 리다이렉트(예: `/azure/...`→`/en-us/azure/...`)는 **갱신 대상이 아니며**(영구적 302이 정상), 그대로 둡니다.
  - **추적 파라미터**(`?icid=...`, `utm_*` 등)는 원본에 없었다면 추가하지 않습니다. 단 `?view=`·`?tabs=`·`?pivots=`는 **버전 선택자이며 추적이 아니므로** 벗기지 않습니다(벤더가 문서 버전을 구분하는 정식 파라미터).
  - 즉 "도메인·경로가 실제로 바뀐 것"만 최종 URL로 갱신하고(예: `docs.anthropic.com`→`platform.claude.com`, `azure/ai-foundry`→`azure/foundry`, NIST `/publications/detail/sp/800-145/final`→`/pubs/sp/800/145/final`), 로케일·파라미터 차이만 있는 리다이렉트는 유지합니다.
  - 리다이렉트 현황은 주간 스케줄 링크 점검 리포트(이슈)로 추적합니다.
  - **대량 링크 현행화는 link-refresh 게이트 경로**를 씁니다: `policy_action: "link-refresh"` 패킷(빈 `claim_ledger` 허용 + `link_refresh.url_map`/`manifest_sha256`)을 붙입니다. `link-refresh` 라벨은 선택 사항이며 가드 실행 조건이 아닙니다. 분류기는 모든 경로를 C로 두어 사람 승인을 요구하고, CI의 `link-refresh-guard`가 '재구성 매칭'으로 URL 외 변경이 없음을 전수 검증합니다. 사람은 URL의 내용·판본·soft-404 여부도 확인합니다. 상세는 `.editorial/README.md`.
- 인증이 필요한 콘솔·포털 URL(예: `console.aws.amazon.com`)은 검사 오탐을 유발하므로 `참고하기`에 넣지 말고, 불가피하면 `lychee.toml`의 `exclude`에 등록합니다.
- 링크 대체 시에도 벤더 열 순서·벤더별 그룹핑(`### AWS`/`### Azure`/`### Google Cloud`/`### OCI`) 규약을 유지합니다.

## 월간 새 소식과 미매핑 후보 검토

월간 이슈의 봇 요약은 발굴 결과입니다. 이슈가 닫혔거나 매핑 결과가 없다는 이유만으로 모든 발표 또는 문서가 검증됐다고 판단하지 않습니다. 자동 수집 범위 밖의 발표도 벤더 공식 새 소식과 릴리스 노트에서 확인하고, 원장에 없던 후보는 월간 이슈에서 추적합니다.

1. **범위와 원장 확인** — 검토 마감일과 대상 벤더를 명시하고, 월간 이슈와 `monthly-review-state` 브랜치의 `monthly-review/YYYY-MM.json`을 최신 상태로 읽습니다. 이전 달 이슈가 닫혔더라도 현행 원장의 `carried_from`과 `backlog`를 확인해 이월된 미완 후보를 포함합니다. 원장 위치와 상태 설명은 [월간 워크플로 가이드](.github/workflows/README.md)를 참고하세요.
2. **미매핑 분류** — `items`에서 `axis: 3`, `path: null`인 후보를 살펴봅니다. ID·상태·출처 URL을 기록하고, 원문 발표일이 마감일 이내인지 확인합니다. 미매핑은 신규 문서가 필요하다는 뜻이 아니므로 먼저 기존 ko 문서와 대조합니다. 기존 문서 반영 후보, 이미 반영, 범위 밖·낮은 관련성, 검증 불가, 구조 확장 제안으로 구분하고 중복과 확인하지 못한 항목을 따로 집계합니다. `open`이나 `hold`는 계속 미완이며, 미확인을 완료로 바꾸지 않습니다.
3. **공식 출처와 독립 검토** — 제목이나 자동 매칭만으로 판정하지 않고 벤더 공식 발표와 제품 문서의 실제 내용을 확인합니다. 발표일과 출시 상태(GA·프리뷰), 적용 대상·리전·운영 제약을 구분하고, 기존 서술과의 모순이나 누락을 식별합니다. 공식 페이지가 동적이거나 접근되지 않으면 다른 공식 자료로 교차 확인하고, 입증하지 못한 내용은 보류합니다. 에이전트들과 나눠 검토할 경우 담당 벤더·후보 범위와 읽기/수정 권한을 명확히 하고, 각 결과에 후보 ID·출처·기존 문서 경로·우선순위·확인 한계를 남깁니다.
4. **반영과 검증** — 사실 변경은 ko를 먼저 수정하고 en·ja에 동일하게 반영하며 `.editorial/packets/`에 주장별 공식 근거와 실제 인용을 기록합니다. 문서 전체를 공식 출처와 검토하지 않았다면 일부 수정만으로 기준 월을 올리지 않습니다. 새 카테고리·문서·사이드바 등 구조 확장은 별도 제안과 5개 에이전트 중 3표 이상의 의결이 필요합니다. 기존 문서에 내용을 추가하는 것과 구분합니다.
5. **완료와 이월** — PR에 처리한 후보 ID와 검토·검증 범위를 명시하고 필수 CI와 사람의 문서 머지 승인을 확인합니다. 실제 처리된 항목만 근거와 PR을 연결해 원장에 반영하고, 미확인·미처리 항목은 남겨 다음 월에 이어갑니다. 원장 갱신 전 최신 상태를 다시 읽고 동시 실행 중인 워크플로 변경을 덮어쓰지 않도록 합니다. 일시 파일이나 개별 에이전트 보고서만 유일한 기록으로 두지 않습니다.

예를 들어 2026년 11월 검토에서는 미매핑된 ELB for Envoy를 ALB의 기능으로 가정하지 않고 공식 문서로 별도 ELB 유형임을 확인한 뒤 기존 로드밸런서 비교 문서에 추가했습니다. [PR #309](https://github.com/cloudpickr/cloudpick-docs/pull/309)는 해당 항목과 확인된 AWS 명칭·일관성 오류만 처리한 사례이며, 나머지 미매핑 후보 전체를 완료했다는 의미는 아닙니다.

## PR 체크리스트

- [ ] 수정한 문서의 `문서 기준` 마커가 현재 내용과 맞습니다 (ko/en/ja 각 표준 문구).
- [ ] 새로 추가한 기술 사실에는 공식 문서 또는 표준 문서 근거가 있습니다.
- [ ] 변동성 높은 정보는 공식 링크 중심으로 작성했습니다.
- [ ] `npm run build`가 성공합니다 (내부 링크 검증 포함 — 깨진 내부 링크·누락 파일 없음).
- [ ] **문서를 하위 디렉터리로 이동·분할했다면**, 그 문서의 모든 상대 링크(`../`, `./`) 깊이를 새 위치 기준으로 재계산했습니다. (아래 "상대 링크 깊이 함정" 참고 — `starlight-links-validator`는 통과해도 브라우저에서 404가 날 수 있음)
- [ ] `참고하기`의 외부 링크가 모두 유효합니다 (CI `External Link Check` 통과 — 깨진 링크는 즉시 제거·대체).
- [ ] `python3 scripts/lint-docs-consistency.py` 통과 (로케일 대칭성 · 문서 기준 마커 · 접이식 `<details>` 금지).
- [ ] `python3 scripts/lint-mermaid.py` 통과 (Mermaid 파싱 안전성).
- [ ] `python3 scripts/lint-strikethrough.py` 통과 (범위 표기에 반각 `~` 대신 엔대시 `–`, 일본어는 전각 `～`).
- [ ] `python3 scripts/lint-emphasis.py` 통과 (볼드 `**` 경계가 구두점·CJK와 밀착해 깨지지 않음).
- [ ] 보조 정보는 원시 HTML·각주가 아니라 Starlight aside(`:::note` 등)로 작성했습니다.
- [ ] 새 문서를 추가했다면 `astro.config.mjs` sidebar에 포함했습니다.
- [ ] ko 문서를 추가·수정했다면 en·ja 번역도 같은 내용으로 반영했고, 3개 로케일의 파일 구조가 대칭이며 내용(사실·날짜·구조)이 일치합니다.
- [ ] 새 카테고리·사이드바 구조 변경이라면 멀티에이전트 과반 의결(5개 중 3표 이상)을 거쳤습니다.

## 문서 리뷰 기준

대규모 갱신 시에는 빌드 통과만으로 머지하지 않습니다.

1. **구조** — frontmatter, 문서 기준, 참고하기 필수
2. **사실 정확성** — 벤더 공식·표준 대비 과장, 구식 시제, 제품명·URL 불일치
3. **교차 정합** — 깨진/중복 링크, 문서 간 모순 수치
4. **벤더 중립** — 열 순서, 근거 없는 최상급 표현
5. **변동성 정보** — 가격·리전·SLA는 공식 링크 포함
6. **독자 접근성** — 신규 섹션 도입 설명, 모호한 표현


## 편집 리뷰 게이트와 장애 대응 (required 체크)

`editorial-review`·`editorial-c-approval`은 master 브랜치 보호의 **required 체크**입니다.
`editorial-review`는 문서(`src/content/docs/**`)를 바꾸는 PR에 대해 Cloudflare AI Gateway
(Workers AI 무료 티어)로 자동 편집 리뷰를 수행하며, **fail-closed** 설계입니다 — 게이트웨이
장애/토큰 만료/쿼터 소진은 승인(pass)으로 바뀌지 않고 `error`(비통과)로 남습니다. 이는
"리뷰가 실제로 일어났다"는 무결성을 보장하기 위함입니다.

- `src/content/docs/**`를 바꾸지 않는 PR(코드·워크플로·루트 운영 지침 등)은 `feature-only`로 자동 통과하며, 별도 사람 문서 승인을 요구하지 않습니다. 필요한 테스트·필수 CI는 그대로 적용합니다. 혼합 PR은 문서 변경 부분에 A/B/C 정책을 적용합니다.
- 일시적 흔들림(429/5xx/타임아웃)은 리뷰어가 짧게 재시도(최대 2회)해 흡수합니다.

### 게이트웨이 장애로 문서 PR이 막힐 때

`editorial-review` 체크 요약의 에러 분류를 먼저 확인하세요:

- **`auth`(401/403 — 토큰 만료/권한 오류)** — **`AI_GATEWAY_TOKEN`을 교체**하고 체크를
  재실행하세요. 이 경우 관리자 우회(`--admin`)를 **쓰지 마세요**: 리뷰가 실제로 돌지 않은 채
  문서가 통과됩니다. (스케줄 헬스체크 워크플로가 토큰 만료를 사전에 이슈로 알립니다.)
- **`quota`(429 — 무료 티어 소진)** — 한도 회복(일일 리셋)을 기다린 뒤 재실행하세요.
- **`unreachable`(네트워크/DNS/5xx — 프로바이더 장애)** — 아래 관리자 우회 절차를 따릅니다.

### 관리자 우회 절차 (genuine outage 한정)

게이트웨이가 실제로 장애(`unreachable`)이고 문서를 즉시 머지해야 할 때만, 저장소 관리자는
다음 절차로 우회할 수 있습니다(`enforce_admins=false`이므로 관리자에 한해 가능):

1. **나머지 6개 required 체크(build, docs-consistency-lint, link-check, mermaid-lint,
   strikethrough-lint, editorial-c-approval)가 모두 초록인지 반드시 확인**하세요.
   `--admin`은 `editorial-review`뿐 아니라 **7개 체크 전부를 우회**합니다 — 빌드/링크 깨짐이
   함께 통과되지 않도록 육안 확인이 필수입니다.
2. 우회 사유를 PR 코멘트로 남기고 `editorial-review-bypassed` 라벨을 답니다.
3. 머지:
   ```bash
   gh pr merge <PR번호> --squash --admin
   ```
4. **게이트웨이 복구 후**, 우회로 머지된 문서에 대해 편집 리뷰 워크플로를
   `workflow_dispatch`로 재실행해 감사 공백을 메웁니다.

`auth`(토큰 만료)에는 이 우회를 쓰지 않습니다 — 토큰을 교체하면 정상 리뷰가 되살아납니다.

### required 체크 임시 롤백 (최후 수단)

게이트웨이 장애가 장기화되어 다수 PR이 막히면, 관리자는 editorial 두 체크를 일시적으로
required에서 내릴 수 있습니다(장애 해소 후 다시 승격):

```bash
bash .editorial/enforce_required_checks.sh apply-rollback   # editorial 2개 제거(결정론적 5개 유지)
bash .editorial/enforce_required_checks.sh apply-enforce    # 복구 후 다시 required 승격
```
