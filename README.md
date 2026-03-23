# Email Campaign Analysis

A complete end-to-end analysis of email marketing campaign performance across different campaign types, audience segments, and months using Python and SQL.

---

## Project Overview

This project analyzes 20 email marketing campaigns sent between January–May 2024, covering 4 audience segments and 8 campaign types. The goal was to identify which campaigns drive the highest engagement, which segments respond best, and where unsubscribe risk is highest.

---

## Tools Used

- **Python** (Pandas, Matplotlib) — data cleaning, metric calculation, and chart generation
- **SQL** (SQLite) — business queries and segmentation analysis
- **Excel / CSV** — raw data storage

---

## Key Findings

| Metric | Result |
|---|---|
| Best Campaign Type | Promo - Flash Sale — 52% open rate |
| Best Audience Segment | All Subscribers — 44.13% avg open rate |
| Highest Volume Campaign | Weekly Newsletter — 33,700 emails sent |
| Highest CTR | Promo - Flash Sale — 31% CTR |
| Highest Unsubscribe Risk | Promo campaigns — up to 1.4% unsubscribe rate |
| Lowest Performing Segment | Inactive Users — 20.52% open rate |

---

## SQL Analysis

Four business queries were written to answer key questions:

1. **Which campaign types have the highest open and click rates?**
2. **Which audience segment performs best?**
3. **Which campaigns reached the most people?**
4. **Which campaigns carry the highest unsubscribe and bounce risk?**

See `queries.sql` for full query code.

---

## Python Analysis

The `analysis.py` script:
- Loads and cleans the raw CSV data
- Calculates open rate, CTR, unsubscribe rate and bounce rate per campaign
- Analyzes performance by campaign type, segment and month
- Generates 4 charts saved in the `/charts` folder

---

## Charts Generated

- `open_rate_by_type.png` — Bar chart of average open rate per campaign type
- `ctr_by_segment.png` — Bar chart of average CTR per audience segment
- `monthly_open_rate.png` — Line chart of monthly open rate trend
- `open_rate_vs_ctr.png` — Scatter plot of open rate vs CTR per campaign

---

## Project Structure

```
email-campaign-analysis/
├── email_campaigns.csv     # Raw dataset (20 campaigns)
├── analysis.py             # Python analysis script
├── queries.sql             # SQL business queries
├── README.md               # Project documentation
└── charts/
    ├── open_rate_by_type.png
    ├── ctr_by_segment.png
    ├── monthly_open_rate.png
    └── open_rate_vs_ctr.png
```

---

## About

Built by **David Omoefe** — Data Analyst with hands-on experience in email marketing analytics from GAOTek Inc.

- Portfolio: https://omoefe-david.github.io/David_Omoefe.github.io/
- LinkedIn: https://www.linkedin.com/in/david-omoefe-051b70282
- Email: othukeomoefe@gmail.com
