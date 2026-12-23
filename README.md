# Japan Foreign Capital Monitor

**Research questions:** What are major global investment funds buying in Japan, and what are they selling? Who finances the next buyer?

This public research register tracks Japanese corporate acquisitions, real estate, infrastructure, development and divestments by overseas financial sponsors and institutional investors. It is not a forecast or an investment recommendation.

## Data
- [Deal register](data/deals.json) — December 22, 2026 snapshot: 77 selected transaction records, including acquisitions, strategic investments, development and divestments; not a count of completed overseas acquisitions.
- [Detailed exit register](data/exits.json) and [Japanese exit report](reports/2026-12-21-exits-ja.md) — 22 selected 2026 exit transactions (15 previously registered, 7 additions), including acquisition histories, exit value definitions, subsequent buyer financing and uncertainty.
- [Institutional fund capital commitments](data/funding_commitments.json) — eleven selected Japan-focused capital commitments, targets and financing platforms, including historical/contextual entries; separate from underlying asset transactions.
- [Review batch 2](data/reviews/2026-12-21.json) [review batch 3](data/reviews/2026-12-21-batch-03.json) [review batch 4](data/reviews/2026-12-21-batch-04.json) and [review batch 5](data/reviews/2026-12-21-batch-05.json) — source verification decisions and deferred leads.
- [Investor watchlist](config/investors.json) — 50 candidate investment organizations; not a claim all invest in Japan.

- [Year-end analysis snapshot](data/analysis/2026-12-21.json) and [Japanese summary](reports/2026-12-21-summary-ja.md) — sector, sponsor, region, reported transaction scale and exit analysis of the selected register; 53 core cases plus separately classified context and divestments, based on the earlier 69-record immutable analysis snapshot, before the seven exit additions.

- [Japanese chapter 1 draft — sponsor-by-sponsor purchases and exits](reports/2026-12-21-chapter1-ja.md) — comparison of 13 groups with eight additional investment cases/groups, using the 76-record / 22-exit snapshot.
- [Japanese chapter 2 draft — detailed divestments by sector](reports/2026-12-21-chapter2-ja.md) — 22 exit cases, with acquisition histories, exit structures, source links, and status qualifications.
- [Japanese chapter 3 draft — acquisitions by sector](reports/2026-12-22-chapter3-ja.md) and [Acquisition-side register](data/acquisitions.json) — 54 selected acquisition/equity cases (including planned and reported cases), and 3 separately classified development/project cases. Updated Wacom, OMRON and Taiyo records; historical December 21 snapshots remain unchanged.
- [Japanese chapter 4 — Japan-focused fundraising and investment platforms](reports/2026-12-22-chapter4-ja.md) and [regional funds, office expansions and proposed projects](data/investment_platforms_2026.json) — public fund-level information; distinguish actual commitments from targets, capacity and reported plans.
- [Japanese chapter 5 — Japan as an investment sourcing and exit market](reports/2026-12-23-chapter5-ja.md) — concluding interpretation of the verified case studies.
- [GIC logistics / GLP historical supplement](reports/2026-12-21-gic-logistics-ja.md) — separate historical research; not included in the 2026 transaction counts.

## Coverage and methodology
- Initial focus: deals announced in 2026 and deals announced earlier whose completion fell in 2026. Expand coverage back to 2020 only as sources permit.
- Prioritize official investor and target releases, Japanese exchange disclosures and JETRO. Use reputable financial press for figures not officially disclosed; record the source and label estimates.
- The unit is a transaction, not an article. A competing offer, subsequent completion, or asset sale by one foreign investor to another must not be counted twice. Buyer and seller are separate fields. A later distinct resale is a separate transaction.
- Separate acquisitions, divestments and development projects. The exit register references master IDs, including sponsor-to-sponsor transactions; it is not an additional total. Separate non-overlapping disposals of a property from the original whole-asset entry, and do not duplicate the original price. Capture status and announcement/completion dates separately. Do not treat planned deals as completed.
- Amounts distinguish equity, enterprise, partial stake, whole asset, target end value and other bases. Missing amounts are null, not zero; do not combine incommensurable values or claim total foreign capital inflows from deal values. Preserve original currency.
- `buyer_region` is sponsor domicile or reported base, not source of ultimate investor money. No inferred beneficial ownership. Manager location alone does not establish the origin of invested capital; domestic-funded acquisitions and portfolio-company add-ons are distinguished. Operating-company investments are contextual and excluded from fund-only totals.
- Public, factual summaries and source URLs only; no credentials, personal information or copied paywalled articles.

## Update process
Read the latest register before writing. Review candidate investors and official disclosures for new deals, verify against sources, deduplicate/update existing entries, then commit changes. Preserve historical facts and identify corrections. If nothing is new, leave the register unchanged. A run failure is not evidence of no investment activity.

## Limitations
The seed is a non-exhaustive research sample; some amounts and statuses are provisional or missing. The watchlist is a starting point, not a ranking of the largest investors. This repository is not an official statistical dataset.

## Japanese
世界の巨大ファンドはいま日本の何を買い、何を売っているのか？ 2026年の案件を起点として、投資対象・買い手・取引規模・売却・取引状況を継続記録します。価格予想や個別銘柄の推奨は対象外です。

## Automated discovery
GitHub Actions runs at 23:17 UTC (08:17 Japan time / 07:17 Singapore time the following day), and can also be started manually from the Actions tab. [Discovery workflow](.github/workflows/discover.yml) rotates ten of the fifty watchlist entries each day and runs four broad English/Japanese news RSS searches. It stores headlines and links in `data/candidates.json` and coverage/failure logs in `data/runs/`. The RSS results are incomplete, may include irrelevant or duplicate leads, and are **not verified acquisition facts**. The automated script never modifies `data/deals.json`; a separate review against primary sources is required before promotion to the research register. No external API key is required. Scheduled workflows may be delayed or disabled after 60 days of repository inactivity. See [GitHub workflow documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).
