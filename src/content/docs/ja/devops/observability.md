---
title: "統合可観測性アーキテクチャ"
description: "マルチクラウド環境でログ、メトリクス、トレースを統合する可観測性アーキテクチャパターンについて説明します。"
---

> 文書基準: 2026年10月

:::note
単一クラウドモニタリングの基礎は[モニタリング](../../devops/monitoring/)を参照してください。SLI/SLO/SLAの概念は[SLI/SLOとエラーバジェット](../../devops/slo/)で扱っています。本文書は**マルチクラウド環境でどのように可観測性を統合するか**に焦点を当てます。
:::

## なぜ統合が課題なのか

マルチクラウド環境では、各ベンダーが独自の可観測性ツールを提供します。

| ベンダー | ログ | メトリクス | トレース |
| --- | --- | --- | --- |
| AWS | CloudWatch Logs | CloudWatch Metrics | X-Ray (SDKとデーモンはメンテナンスモード。新規計測にはOpenTelemetryを推奨) |
| Azure | Azure Monitor Logs | Azure Monitor Metrics | Application Insights |
| Google Cloud | Cloud Logging | Cloud Monitoring | Cloud Trace |
| OCI | OCI Logging | OCI Monitoring | OCI APM |

これらのツールを個別に運用すると:

- **サイロ化** — 1つのリクエストが複数のクラウドを経由すると、全体の流れを追跡しにくい
- **重複コスト** — 各プラットフォームのライセンス、ストレージ、教育コスト
- **一貫性の欠如** — ダッシュボードとアラートが分散し、運用チームが混乱
- **ベンダーロックイン** — 特定のツールに深く依存すると移行コストが増加

## OpenTelemetry標準

[OpenTelemetry](https://opentelemetry.io/)はCNCFプロジェクトで、**ベンダー中立の可観測性標準**を提供します。ログ/メトリクス/トレースを統一された方式で収集します。

```mermaid
graph LR
    A1[AWSワークロード] --> O[OpenTelemetry<br/>Collector]
    A2[Azureワークロード] --> O
    A3[Google Cloudワークロード] --> O
    A4[OCIワークロード] --> O
    O --> B[中央可観測性<br/>プラットフォーム]
```

- **Language SDK** — 主要言語（Java、Python、Go、JavaScript、.NETなど）向けの計測ライブラリ
- **Collector** — データを収集・加工・転送するエージェント
- **Semantic Conventions** — 属性の名前と意味を定める規約 (例: `http.request.method`、`service.name`)

ベンダー公式サポート:

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers) — [Managed OpenTelemetry for GKE](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/managed-otel-gke) (GA) はクラスター内でOTLPのログ、メトリクス、トレースを収集します。
- [OCI OpenTelemetryサポート](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)

## 統合パターン

### 1. Fan-in（中央集約）

各クラウドワークロードのデータを1つの中央プラットフォームに送信します。

```mermaid
graph LR
    A[AWS] --> C[中央プラットフォーム]
    B[Azure] --> C
    G[Google Cloud] --> C
    O[OCI] --> C
```

- **メリット** — 単一ダッシュボード、クロスクラウド相関分析
- **デメリット** — 中央プラットフォームが単一障害点になる、データ移動コスト
- **用途** — 一般的なマルチクラウド運用組織

### 2. Fan-out（クエリ連合）

各クラウドにデータを保持し、参照時点で複数のソースに同時クエリを実行します。

```mermaid
graph LR
    U[運用者·クエリ] --> F[クエリ連合層]
    F --> A[AWSログ]
    F --> B[Azureログ]
    F --> G[Google Cloudログ]
```

- **メリット** — 元データの継続的な複製を減らせる
- **デメリット** — クエリの遅延、連合エンジンが必要
- **使用** — 元データを各クラウドに保持する必要があるときに検討します。Grafanaのデータソースから参照する場合も、クエリ結果の転送経路を確認してください。

### 3. ハイブリッド

重要なメトリクスのみ中央集約し、詳細ログは元の場所に保持します。

## サードパーティプラットフォーム比較

サードパーティプラットフォームを使うと、複数のクラウドの可観測性データを1つのツールで参照できます。

| プラットフォーム | 特徴 | 備考 |
| --- | --- | --- |
| [Datadog](https://www.datadoghq.com/) | ダッシュボード、クラウド連携、APM | SaaS |
| [New Relic](https://newrelic.com/) | フルスタックAPM、データ取り込み量とユーザーまたはコンピューティングに基づく課金 | SaaS |
| [Dynatrace](https://www.dynatrace.com/) | Dynatrace Intelligenceによる異常検知と根本原因分析 | エンタープライズ |
| [Splunk](https://www.splunk.com/) | Observability CloudのAPM、Splunk Platformのログ連携 | エンタープライズ |
| [Elastic Observability](https://www.elastic.co/observability) | ログ、メトリクス、トレース分析 | セルフホスティング可能 |
| [Grafana Cloud](https://grafana.com/products/cloud/) | マネージドPrometheusメトリクス、Lokiログ、Tempoトレース | OpenTelemetry取り込みをサポート |

## 自前構築スタック

クラウドの移植性とコスト管理が重要であれば、オープンソーススタックを自前で構築できます。

| 領域 | オープンソース |
| --- | --- |
| メトリクス | [Prometheus](https://prometheus.io/), [Thanos](https://thanos.io/), [VictoriaMetrics](https://victoriametrics.com/) |
| ログ | [Elasticsearch](https://www.elastic.co/docs/reference/elasticsearch/)、[OpenSearch](https://opensearch.org/)、[Loki](https://grafana.com/oss/loki/) |
| トレース | [Jaeger](https://www.jaegertracing.io/), [Tempo](https://grafana.com/oss/tempo/) |
| ダッシュボード | [Grafana](https://grafana.com/) |
| コレクター | [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/), [Fluent Bit](https://fluentbit.io/) |

CNCFの[Cloud Native Landscape — Observability](https://landscape.cncf.io/guide#observability-and-analysis)に全体のエコシステムがまとめられています。

## コストに関する考慮事項

可観測性のコストを見積もる際は、プラットフォームごとの取り込み、保持、クエリの料金を分けて確認します。クラウド間の転送ではイグレス料金も考慮します。

### 主なコスト要因

- **ログ取り込み量** — ログレベルによって保存されるイベントが変わるため、環境ごとに取り込み量を測定
- **メトリクスのカーディナリティ** — 一意のラベルの組み合わせが増えると時系列数も増加 (例: ユーザーID別メトリクス)
- **トレースサンプリング** — 必要なエラーと遅延の事例を保持しながら保存量を抑えるポリシーを検証
- **クラウド間イグレス** — Fan-in構成でクラウドごとの転送量とイグレス料金を確認

### コスト削減戦略

- **サンプリング** — トレースは代表性のみ維持
- **圧縮/階層化** — 古いログは低コストのストレージへ移動
- **フィルタリング** — 収集段階で不要なログを除去
- **集約** — 生ログの代わりに集約済みメトリクスのみ中央へ送信
- **リージョン内処理** — 可能であればリージョン内で集約した後、メトリクスのみ送信

## マルチクラウド統合モニタリング（Single Pane of Glass）

AWS CloudWatch、Azure Monitor、Google Cloud Monitoringを個別に確認するのは非効率です。マルチクラウド環境では、**1か所ですべてのクラウドの状態を確認できる統合ダッシュボード**が必要です。

| アプローチ | 説明 | ツール |
| --- | --- | --- |
| **OpenTelemetry標準化** | ベンダー中立の計測 → 単一バックエンドで収集 | OTel Collector + Grafana/Datadog |
| **サードパーティ統合プラットフォーム** | 接続したソースのメトリクスとログを1つのSaaSで参照 | Datadog、New Relic、Dynatrace、Splunk |
| ベンダーネイティブ統合 | AWSテレメトリとAzureのプラットフォームログ、メトリクス、Application Insightsトレースを統合 | [Amazon CloudWatch Omni](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-cloudwatch-omni-microsoft-azure/) |
| **オープンソーススタック** | バックエンドとダッシュボードを自前で運用 | Prometheus + Grafana + Loki + Tempo |

**統合モニタリング構成時の考慮事項:**

- 各ベンダーのネイティブメトリクスをOTelまたはPrometheus形式に変換
- アラートを共通ツール (PagerDuty、Jira Service Managementなど) に転送
- ダッシュボードでベンダー別フィルタリングが可能なようにタグ/ラベルを標準化
- コスト: プラットフォームごとの課金単位を確認し、ログ量を管理

## 実装チェックリスト

マルチクラウド可観測性の導入時に確認すべき項目:

- [ ] OpenTelemetry標準を使用してベンダー依存の計測を回避する
- [ ] `service.name` や `deployment.environment.name` などの共通属性規約を定義
- [ ] トレースサンプリングポリシーの設定(ヘッドサンプリング/テールサンプリング)
- [ ] ログレベル別の収集/保存ポリシー策定(例: ERROR 90日、INFO 7日)
- [ ] クラウドネイティブメトリクス(CPU、ネットワーク)はベンダーツールを維持
- [ ] アプリケーションのメトリクス/トレースは中央プラットフォームに統合
- [ ] SLO定義とエラーバジェットダッシュボードの構成([SLI/SLOとエラーバジェット](../../devops/slo/)を参照)
- [ ] アラートルーティングを標準化 (PagerDuty、Jira Service Managementなど)
- [ ] コストモニタリング(可観測性プラットフォーム自体のコスト)

## 継続的に取り組むべきこと

- **ダッシュボード/アラートの定期レビュー** — 四半期ごとにダッシュボードが現在のアーキテクチャを反映しているか確認します。
- **アラートノイズの除去** — 無視されるアラートは削除するか閾値を調整します。アラート疲れは実際の障害を見逃す原因になります。
- **SLOベースのアラートチューニング** — エラーバジェット消費速度ベースのアラートに切り替えるとノイズが減少します。

## よくある間違い

- **すべてのログをDEBUGレベルで中央プラットフォームに送信** — 収集コストが急増します。環境別のログレベルポリシー(本番はWARN以上)を策定してください。
- **高カーディナリティのメトリクスラベルを使う** — ユーザーIDやリクエストIDなどの値は時系列数を増やします。詳細分析にログやトレースを使えるか検討してください。
- **サンプリングポリシーなしですべてのトレースを保存** — 保存量を抑える必要がある場合は、テールサンプリングでエラーや高遅延などの保持条件を設定します。Collectorの容量と実際の保持率を測定してください。

## 関連ドキュメント

- [モニタリング](../../devops/monitoring/)
- [SLI/SLO](../../devops/slo/)
- [プラットフォームエンジニアリング](../../devops/platform-engineering/)
- [セキュリティポスチャー管理](../../security/security-posture/)

## 参考資料

### 標準とオープンソース

- [OpenTelemetry公式ドキュメント](https://opentelemetry.io/docs/)
- [CNCF Observability TAG](https://github.com/cncf/tag-observability)
- [Cloud Native Observability Landscape](https://landscape.cncf.io/guide#observability-and-analysis)

### AWS

- [AWS Distro for OpenTelemetry (ADOT)](https://aws-otel.github.io/)
- [CloudWatchドキュメント](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/)
- [AWS X-Rayドキュメント](https://docs.aws.amazon.com/xray/)

### Azure

- [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview#getting-started)
- [Application Insightsドキュメント](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitorドキュメント](https://learn.microsoft.com/azure/azure-monitor/)

### Google Cloud

- [Google Cloud OpenTelemetry](https://docs.cloud.google.com/stackdriver/docs/opentelemetry/application-developers)
- [Cloud Loggingドキュメント](https://docs.cloud.google.com/logging/docs)
- [Cloud Monitoringドキュメント](https://docs.cloud.google.com/monitoring/docs)
- [Cloud Traceドキュメント](https://docs.cloud.google.com/trace/docs)

### OCI

- [OCI APM OpenTelemetry](https://docs.oracle.com/en-us/iaas/application-performance-monitoring/doc/configure-open-source-tracing-systems.html)
- [OCI Loggingドキュメント](https://docs.oracle.com/en-us/iaas/Content/Logging/home.htm)
- [OCI Monitoringドキュメント](https://docs.oracle.com/en-us/iaas/Content/Monitoring/home.htm)
