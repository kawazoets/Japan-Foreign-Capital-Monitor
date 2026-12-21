# Japan Foreign Capital Monitor

**Research question:** What are major global investment funds buying in Japan?

This public research register tracks Japanese corporate acquisitions, real estate, infrastructure, development and divestments by overseas financial sponsors and institutional investors. It is not a forecast or an investment recommendation.

## Data
- [Deal register](data/deals.json) — initial December 21, 2026 snapshot, 32 candidate transactions (29 previously discussed plus 3 divestments).
- [Investor watchlist](config/investors.json) — 50 candidate investment organizations; not a claim all invest in Japan.

## Coverage and methodology
- Initial focus: deals announced in 2026 and deals announced earlier whose completion fell in 2026. Expand coverage back to 2020 only as sources permit.
- Prioritize official investor and target releases, Japanese exchange disclosures and JETRO. Use reputable financial press for figures not officially disclosed; record the source and label estimates.
- The unit is a transaction, not an article. A competing offer, subsequent completion, or asset sale by one foreign investor to another must not be counted twice. Buyer and seller are separate fields. A later distinct resale is a separate transaction.
- Separate acquisitions, divestments and development projects. Capture status and announcement/completion dates separately. Do not treat planned deals as completed.
- Amounts distinguish equity, enterprise, partial stake, whole asset, target end value and other bases. Missing amounts are null, not zero; do not combine incommensurable values or claim total foreign capital inflows from deal values. Preserve original currency.
- `buyer_region` is sponsor domicile or reported base, not source of ultimate investor money. No inferred beneficial ownership. Operating-company investments are contextual and excluded from fund-only totals.
- Public, factual summaries and source URLs only; no credentials, personal information or copied paywalled articles.

## Update process
Read the latest register before writing. Review candidate investors and official disclosures for new deals, verify against sources, deduplicate/update existing entries, then commit changes. Preserve historical facts and identify corrections. If nothing is new, leave the register unchanged. A run failure is not evidence of no investment activity.

## Limitations
The seed is a non-exhaustive research sample; some amounts and statuses are provisional or missing. The watchlist is a starting point, not a ranking of the largest investors. This repository is not an official statistical dataset.

## Japanese
世界の巨大ファンドはいま日本の何を買っているのか？ 2026年の案件を起点として、投資対象・買い手・取引規模・売却・取引状況を継続記録します。価格予想や個別銘柄の推奨は対象外です。
