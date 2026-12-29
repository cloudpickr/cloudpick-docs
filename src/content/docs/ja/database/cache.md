---
title: "キャッシュとインメモリデータベース"
description: "インメモリキャッシュの概念、キャッシュパターン、ベンダー別マネージドサービスを比較します。"
---

> 文書基準: 2026年12月

## 概要

データベース照会はディスクI/Oのため、メモリ照会より遅くなります。**インメモリキャッシュ**は頻繁に参照されるデータをメモリに置き、応答時間を短縮します。Redisのドキュメントはサーバー処理時間をサブマイクロ秒の範囲と説明しています。

:::note
キャッシュ運用時に注意すべきアンチパターン(永続ストレージのように使用、TTL未設定、キャッシュ依存アーキテクチャなど)は、[データベース運用 — キャッシュアンチパターン](../../database/operations/#キャッシュ運用時の注意事項)を参照してください。
:::

## キャッシュパターン

| パターン | 動作 | 適した場合 |
| --- | --- | --- |
| **Cache-Aside** | アプリがキャッシュ確認 → ミス時にDB照会 → キャッシュ保存 | 読み取り中心、最も一般的 |
| **Write-Through** | アプリがキャッシュに書き込み → キャッシュがDBに同期書き込み | 整合性が重要、書き込み遅延許容 |
| **Write-Behind** | アプリがキャッシュに書き込み → キャッシュが非同期でDBに書き込み | 書き込み性能が重要、一時的な不整合許容 |
| **Read-Through** | キャッシュがDB照会を代行 | キャッシュライブラリがDB連携をサポートする場合 |

## ベンダー別サービス比較

| ベンダー | サービス | エンジン | 特徴 |
| --- | --- | --- | --- |
| AWS | [ElastiCache for Valkey](https://docs.aws.amazon.com/elasticache/) | Valkey(Redisフォーク) | 新規クラスタの既定エンジン。Serverlessオプション。検索はノード型Valkey 8.2以降、Serverless Valkey 9.0または9.1 |
| AWS | [ElastiCache for Redis](https://docs.aws.amazon.com/elasticache/) | Redis OSS | 既存ワークロード互換用 |
| AWS | [MemoryDB for Valkey](https://docs.aws.amazon.com/memorydb/) | Valkey | 耐久性のあるインメモリDB。プライマリDBとして使用可能 |
| Azure | [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview) | Redis Enterprise | Azure Cache for Redisの後継。Enterpriseは2027-03-31、Basic・Standard・Premiumは2028-09-30に終了 |
| Google Cloud | [Memorystore for Valkey](https://cloud.google.com/memorystore/docs) | Valkey | Cluster Mode Enabled/Disabled。レプリカと自動フェイルオーバー |
| Google Cloud | [Memorystore for Redis](https://cloud.google.com/memorystore/docs) | Redis | 既存互換用 |
| OCI | [OCI Cache](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm) | Valkey 9.2（コンソールの既定値、2026.12）。Valkey 8.1・7.2、Redis 7.0 | マネージドキャッシュクラスタ |

:::note
**Valkeyとは?** Redisが2024年にライセンスを変更(BSD → RSALv2/SSPL)したことで、Linux Foundation傘下でBSDライセンスのオープンソースフォークとして登場したプロジェクトです。既存のRedisクライアントと互換性があります。AWSは新規ElastiCacheクラスタの既定エンジンとしてValkeyを使用します。OCI Cacheコンソールは新規クラスタでValkey 9.2を既定で選択します。Redis 7.0またはValkey 7.2のクラスタを9.2にアップグレードするには、先に[Valkey 8.1](https://docs.oracle.com/en-us/iaas/releasenotes/oci-cache/dec2026-valkey-9-2-support.htm)にアップグレードする必要があります。
:::

## Valkey/Redis vs Memcached

| 項目 | Valkey/Redis | Memcached |
| --- | --- | --- |
| **データ構造** | String、Hash、List、Set、Sorted Set、Stream | 単純なデータ型（文字列・オブジェクト） |
| **永続性** | RDB/AOFスナップショット可能 | なし |
| **レプリケーション/HA** | レプリカをサポート。自動フェイルオーバーはSentinelなどで構成 | レプリケーションなし、自動フェイルオーバーなし |
| **Pub/Sub** | サポート | 非サポート |
| **適した場合** | セッションストア、リーダーボード、リアルタイム分析、Pub/Sub | シンプルなキャッシュ |

## いつ何を選ぶか

| 要件 | 推奨 |
| --- | --- |
| DB読み取り負荷分散(一般的なキャッシュ) | ElastiCache・Memorystore Valkey、Azure Managed Redis、OCI Cache (Cache-Aside) |
| セッションストア(TTL + 構造化データ) | Valkey / Redis(Hashタイプ) |
| プライマリDBの代替(耐久性が必要) | MemoryDB for Valkey |
| シンプルなkey-valueキャッシュ | Memcached |
| リアルタイムリーダーボード/カウンター | Valkey / Redis(Sorted Set) |

## よくある間違い

- **キャッシュを永続ストレージのように使用** — キャッシュはいつでも消える可能性があります。オリジナルデータなしでキャッシュのみに保存すると、障害時にデータが失われます。
- **すべてのキーにTTLを設定しない** — TTLなしでキャッシュすると、データが永遠に残りDBとの不整合が発生し、メモリが枯渇します。
- **キャッシュ障害時のfallbackを実装しない** — キャッシュ依存アーキテクチャでキャッシュがダウンすると、サービス全体が停止します。キャッシュミス時のDB直接照会経路を必ず確保してください。

## チェックリスト

- [ ] すべてのキャッシュキーにビジネス要件に合ったTTLが設定されているか
- [ ] キャッシュ障害時にDB直接照会へのfallback経路が実装されているか
- [ ] キャッシュメモリ使用量のモニタリングとeviction戦略(LRU/LFU)を確認したか

## 参考資料

### オープンソース

- [Valkey 公式サイト](https://valkey.io/) — Linux Foundation傘下のRedisフォーク
- [Valkey GitHub](https://github.com/valkey-io/valkey)

### AWS

- [Amazon ElastiCache ドキュメント](https://docs.aws.amazon.com/elasticache/)
- [Amazon MemoryDB ドキュメント](https://docs.aws.amazon.com/memorydb/)

### Azure

- [Azure Managed Redis ドキュメント](https://learn.microsoft.com/en-us/azure/redis/overview)
- [Azure Cache for Redis 終了FAQ](https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq)

### Google Cloud

- [Memorystore ドキュメント](https://cloud.google.com/memorystore/docs)

### OCI

- [OCI Cache ドキュメント](https://docs.oracle.com/en-us/iaas/Content/ocicache/overview.htm)
