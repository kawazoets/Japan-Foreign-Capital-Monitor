# 世界の巨大ファンドはいま日本の何を買っているのか？

2026年12月21日集計。元データ：[data/deals.json](../data/deals.json)（blob SHA: `68b7ade5ab227d58734f6cda51c81f73e28c770e`）。詳細な集計・対象ID・分類対応表：[集計JSON](../data/analysis/2026-12-21.json)。

## 調査対象

登録69件のうち53件を主集計対象とする。売却9件、参考事業会社の取引4件、国内資金・間接的な海外アンカー投資家にとどまる3件は主集計外。完了のみでなく、合意・発表・開発案件を含む。全市場を網羅する統計ではない。地域は運用会社・スポンサーの分類であって、最終的な資金の国籍ではない。

## 1. 業種別

| 業種 | 件数 | 構成比 |
|---|---:|---:|
| 不動産 | 15 | 28.3% |
| 消費・小売・外食 | 9 | 17.0% |
| 製造業 | 8 | 15.1% |
| IT・テクノロジー | 8 | 15.1% |
| インフラ | 4 | 7.5% |
| 医療・ヘルスケア | 3 | 5.7% |
| ホテル | 2 | 3.8% |
| 産業サービス | 2 | 3.8% |
| 教育 | 1 | 1.9% |
| 金融サービス | 1 | 1.9% |

不動産・インフラ・ホテル21件（39.6%）、その他32件（60.4%）。不動産15件の内訳は賃貸住宅・学生住宅運営・サービスアパートメント9件、物流4件、オフィス1件、複合用途不動産企業1件。投資先が運営会社の場合もあるため、建物の戸数・建物数を案件数とは混同しない。

消費分野ではファイントゥデイ、マンダム、Ci FLAVORS、BDLの美容関連4件に加え、小売・飲食・レンタルサービスへの案件が存在する。製造業には日本板硝子、太陽ホールディングス、フジテック、MCJなど大規模な取引がある。

## 2. 運用会社・スポンサーの所在地・拠点別（重複なし）

| 地域 | 件数 |
|---|---:|
| 北米 | 22 |
| アジア | 18 |
| 複数地域 | 8 |
| 欧州 | 3 |
| 中東 | 2 |

複数地域の案件を各地域にも数える場合は北米27件、アジア25件、欧州7件、中東2件。共同投資・競合入札を含む。出資者の最終的な国籍や投資額の比率を示すものではない。

## 3. 投資会社・スポンサーの関与件数

| 投資会社・スポンサー | 件数 | 案件ID |
|---|---:|---|
| Bain Capital | 6 | KAKAKU, MCJ, FINETODAY, ESOL, BAUDROIE, INFORICH |
| Carlyle | 5 | HOGY, NDC, SUGIKO, NIDEC, OMRON |
| GIC | 4 | KKRHOTEL, TRIALGIC, SUGIHDGIC, SAZABY |
| KKR | 4 | TAIYO, ICHIBANYA, SAPPORORE, CIFLAVORS |
| CapitaLand | 3 | OSAKADC, CLAS, CLDC |
| EQT | 3 | KAKAKU, FUJITEC, MAMEZO |
| ESR | 3 | ESR12, ESR3, NARASHINO |
| Hillhouse (incl. Rava) | 3 | SAMTY628, CIRCLACE, DASH8 |
| L Catterton | 2 | FINSTANDARD, HUGE |
| MBK Partners | 2 | ALTEMIRA, SHARINGTECH |
| PGGM | 2 | ESR3, NARASHINO |
| QIA via OQCI Fund | 2 | NII_OQCI, RECRUITEDU |
| Weave Living | 2 | ABERDEEN, WEAVEBGO10 |
| Aberdeen | 1 | ABERDEEN |
| Advent | 1 | JWB |
| Apollo | 1 | NSG |
| Avatar Capital Partners | 1 | AVATAR24 |
| BGO | 1 | WEAVEBGO10 |
| BlackRock | 1 | ASUENE |
| BNP Paribas AM Alts | 1 | ESR3 |
| Brookfield | 1 | DENTSU |
| CVC | 1 | MANDOM |
| DigitalBridge | 1 | NECDC |
| Juniper Assets | 1 | JUNIPER |
| Lone Star | 1 | LONESTAR |
| Longreach Group | 1 | BDL |
| Orchestra Private Equity | 1 | KMCT |
| PAG | 1 | SAPPORORE |
| PGIM | 1 | PGIM |
| SC Capital Partners | 1 | SCHOTEL |
| Temasek | 1 | ASUENE |
| TPG | 1 | ESR12 |
| Trivium Asset Management | 1 | TRIVIUM3 |
| Warburg Pincus | 1 | JSB |

同じ案件に複数社を計上する。カカクコムの競合入札は案件数では1件だがEQT・Bain双方の関与に含む。GICのホテル案件は報道ベース。Hillhouse、CapitaLand等は関連する運用・投資プラットフォームをまとめて表示。ESRは共同投資・運用関与を含む。取得を完了した件数や投資金額のランキングではない。

## 4. 円建て公表取引規模上位（比較のための表示）

53件のうち金額が確認できる記録は24件（円建て20、ドル建て4）、未確認・非公表29件。企業価値、株式取得代金、資産価値、開発後目標価値など金額の性質が異なるため合算しない。

| 投資対象 | 投資家 | 金額（億円） | 金額の性質 | 状況 |
|---|---|---:|---|---|
| 日本板硝子 | Apollo | 5,900 | enterprise_value | 完了 |
| 太陽ホールディングス | KKR; Sekisui Chemical; Kowa | 5,286 | officially_disclosed_total_purchase_price | 公開買付成立 |
| サッポロ不動産開発 | PAG; KKR | 4,770 | enterprise_value | 一部完了 |
| フジテック | EQT | 4,081 | reported_deal_value | 完了（報道・公表資料ベース） |
| 電通本社ビル | Brookfield | 3,000 | reported_deal_value | 取得報道 |
| MCJ | Bain Capital; management | 2,082 | reported_deal_value | 完了（報道・公表資料ベース） |
| ファイントゥデイ | Bain Capital | 2,000 | reported_deal_value | 完了 |
| ジェイ・エス・ビー | Warburg Pincus | 1,914 | reported_deal_value | 完了 |
| ホギメディカル | Carlyle | 1,446 | reported_deal_value | 完了（報道・公表資料ベース） |
| アルテミラ・ホールディングス | MBK Partners | 1,300 | reported_deal_value | 完了 |

サッポロ不動産開発の4,770億円は全体の企業価値で、2026年は51%分の取得のみ完了。カカクコムは46億ドルの報道評価額で競合買付進行中。いずれもその金額が2026年中に投下された海外資金ではない。

## 5. 売却案件（主集計外）

| 投資対象 | 売却側 | 買い手 | 状況 |
|---|---|---|---|
| あゆみ製薬 | Blackstone-led shareholders | GNI Group | 合意 |
| KANAMEL | Carlyle | Nippon Television | 合意 |
| 岩崎電気 | Carlyle | Stanley Electric | 合意 |
| セントラル・タンクターミナル | KKR | Undisclosed institutional investor(s) | 合意 |
| ジャパンシステム・Blueship | Longreach Group | Nippon Comsys | 合意 |
| エトヴォス | L Catterton | Marubeni Consumer Platform | 完了 |
| パシフィックセンチュリープレイス丸の内（オフィス8–31階） | GIC | Hulic-led domestic consortium including Kenedix (reported) | 完了（報道・公表資料ベース） |
| 東京都内の賃貸住宅14物件（Weave・KKR共同事業） | Weave Living; KKR | Undisclosed Southeast Asian institutional investor (reported) | 完了（報道・公表資料ベース） |
| タウンズ（体外診断用医薬品） | Trustar Capital Japan Partners III; TCJP III Co-Investment; Masaki Nonaka (CEO) | Kurabo Industries | 完了 |

9件のうち日本側が買い手の取引は7件（合意4・完了または完了報道3）。全9件中5件は合意段階、4件は完了または完了報道。海外ファンドから国内の引き受け手への資産移動も観測する。これだけで海外資本の流出入や市場全体の傾向を断定しない。

## 要点

- 不動産では、住宅運営・物流施設などの収益資産が目立つ。個別の分譲マンションの購入者を調査した資料ではない。
- 日本企業買収の対象は、製造、消費、ITを含む多様な産業に広がる。
- アジア拠点のファンドも関与するが、香港・シンガポール等の運用拠点と最終的な投資家の資金所在地を混同しない。
- 本レポートは2026年の選定案件の断面。過去との増減や市場の全体量は未検証。
