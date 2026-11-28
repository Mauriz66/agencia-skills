---
name: ads-math
description: "PPC financial calculator and modeling tool. CPA, ROAS, CPL calculations, break-even analysis, impression share opportunity sizing, budget forecasting, LTV:CAC ratio analysis, and MER (Marketing Efficiency Ratio) assessment. Requires zero API access. Works with pasted data from exports. Use when user says PPC math, ad calculator, break-even, budget forecast, ROAS calculator, CPA calculator, impression share, LTV CAC, or MER."
user-invokable: false
---

# PPC Financial Calculator & Modeling

<!-- Created: 2026-04-13 | v1.5 -->
<!-- Source: itallstartedwithaidea/google-ads-skills (PPC math concept) -->

## Process

1. Ask the user what calculation they need (or detect from context)
2. Collect required inputs (from pasted data, exports, or verbal description)
3. Perform calculations with clear formulas shown
4. Present results with interpretation and recommendations
5. Flag any concerning metrics or benchmarks

## Calculators

### 1. CPA Calculator

```
CPA = Total Spend / Total Conversions

Inputs needed:
- Total ad spend (period)
- Total conversions (same period)

Output:
- CPA with period context
- CPA trend (if historical data provided)
- Comparison to industry benchmark (from benchmarks.md)
```

### 2. ROAS Calculator

```
ROAS = Revenue from Ads / Ad Spend
ROAS% = (Revenue - Spend) / Spend × 100

Inputs needed:
- Total ad spend
- Total revenue attributed to ads

Output:
- ROAS as ratio (e.g., 3.5x) and percentage (250%)
- Break-even ROAS (based on margins if provided)
- Comparison to platform benchmarks
```

### 3. Break-Even Analysis

```
Break-Even CPA = Average Order Value × Profit Margin
Break-Even ROAS = 1 / Profit Margin

Inputs needed:
- Average order value (AOV) OR average deal value
- Profit margin (gross margin %)
- Current CPA or ROAS

Output:
- Maximum profitable CPA
- Minimum profitable ROAS
- Current headroom (how far above/below break-even)
- Recommendation: scale, maintain, or cut
```

### 4. Impression Share Opportunity

```
Impression Share Lost (Budget) = opportunity from budget increase
Impression Share Lost (Rank) = opportunity from bid/quality improvement

Revenue Opportunity = Current Revenue × (1 / Current IS - 1)

Inputs needed:
- Current impression share %
- IS lost to budget %
- IS lost to rank %
- Current spend and conversions

Output:
- Estimated additional conversions from full IS
- Budget needed for full IS (estimated)
- Priority: budget increase vs quality improvement
```

### 5. Budget Forecasting

```
Projected Spend = Daily Budget × Days in Period
Projected Conversions = Projected Spend / Historical CPA
Projected Revenue = Projected Conversions × AOV

Scaling scenarios:
- Conservative: +20% budget → estimated impact
- Moderate: +50% budget → estimated impact
- Aggressive: +100% budget → estimated impact (with diminishing returns caveat)

Inputs needed:
- Current daily budget
- Historical CPA (last 30 days)
- Forecast period
- AOV (if revenue projection needed)

Output:
- 3 scenarios with spend, conversions, revenue projections
- Diminishing returns warning for aggressive scaling
- 20% scaling rule reminder (never increase >20% at a time)
```

### 6. LTV:CAC Ratio

```
CAC = Total Marketing Spend / New Customers Acquired
LTV = Average Revenue per Customer × Average Customer Lifespan
LTV:CAC Ratio = LTV / CAC

Inputs needed:
- Total marketing spend (all channels)
- New customers acquired
- Average revenue per customer (monthly or annual)
- Average customer lifespan (months)
- Optional: gross margin for unit economics

Output:
- LTV:CAC ratio with interpretation:
  - <1:1 = losing money on every customer
  - 1:1-2:1 = break-even to marginal
  - 3:1 = healthy (SaaS benchmark)
  - 5:1+ = may be under-investing in growth
- Payback period: months to recover CAC
- Recommendation based on ratio
```

### 7. MER (Marketing Efficiency Ratio)

```
MER = Total Revenue / Total Marketing Spend

Inputs needed:
- Total business revenue (period)
- Total marketing spend across ALL channels (same period)

Output:
- MER ratio (e.g., 5.0x)
- Interpretation:
  - E-commerce: 3-5x typical, 8x+ excellent
  - SaaS: 5-10x typical (higher margins)
  - Local service: 3-8x typical
- Comparison to business-type benchmark
- Note: MER captures blended efficiency including organic, brand, and retention
```

### Incrementality & Advanced Measurement

For advanced accounts evaluating cross-channel contribution:
- **Meta Incremental Attribution** (launched April 2025): AI-powered holdout testing measuring real causal impact. Evaluate if budget exceeds $5K/month.
- **Google Meridian** (2025): Open-source Marketing Mix Model for incrementality measurement across channels.
- These tools complement PPC math calculations by measuring what would NOT have happened without the ad spend.

For large accounts detecting small effects (5% MDE), multiply the 10% MDE sample by ~4x.

## Quick Formulas Reference

| Metric | Formula |
|--------|---------|
| CPA | Spend / Conversions |
| ROAS | Revenue / Spend |
| CTR | Clicks / Impressions × 100 |
| CVR | Conversions / Clicks × 100 |
| CPC | Spend / Clicks |
| CPM | (Spend / Impressions) × 1,000 |
| CPL | Spend / Leads |
| Break-Even CPA | AOV × Margin% |
| Break-Even ROAS | 1 / Margin% |
| LTV | ARPU × Avg Lifespan |
| CAC | Total Marketing / New Customers |
| MER | Total Revenue / Total Marketing |
| Impression Share Opp | Revenue × (1/IS - 1) |

## Output Format

```
## PPC Financial Analysis

### [Calculator Name]

**Inputs:**
- [Listed inputs with values]

**Results:**
| Metric | Value | Benchmark | Status |
|--------|-------|-----------|--------|
| [Metric] | [Value] | [Benchmark] | PASS/WARNING/FAIL |

**Interpretation:**
[1-2 sentence analysis]

**Recommendation:**
[Actionable next step]
```

## Data to Request

If the user doesn't provide enough data, ask for:
- Platform and campaign type
- Time period for analysis
- Spend and conversion data
- Revenue data (if ROAS/break-even needed)
- Margin data (if break-even/LTV needed)
- Business type (for benchmark comparison)

---

# Arquivos de referência (embutidos)

Quando o texto acima mandar ler `references/<arquivo>`, use a seção com esse nome abaixo.


## Arquivo: references/benchmarks.md

# Industry Benchmarks 2026

<!-- Updated: 2026-04-13 | v1.5 -->
<!-- Sources: Claude Research (WordStream/LocaliQ 16K campaigns, Triple Whale 2025), Gemini Research, SplitMetrics 2025 -->

## Google Ads: Search Benchmarks

### All Industries Average (WordStream/LocaliQ 2025, 16K campaigns)
| Metric | Average | YoY Change |
|--------|---------|------------|
| CTR | 6.66% | +3.74% |
| CPC | $5.26 | Up for 87% of industries (fifth consecutive year of increases) |
| CVR | 7.52% | Up for 65% of industries |
| CPL | ~$70 | +5% |

### By Industry (Search)
| Industry | CPC | CTR | CVR | CPL |
|----------|-----|-----|-----|-----|
| Arts & Entertainment | $1.60 | 13.10% | N/A | N/A |
| Travel | $2.12 | N/A | N/A | N/A |
| Restaurants | $2.05 | N/A | N/A | N/A |
| E-commerce | $1.15 | 4.13% | 2.81% | N/A |
| B2B SaaS | $4.50-$8.00 | 4.28% | 1.65% | $100-$200 |
| Education | $6.23 | N/A | N/A | N/A |
| Local Services | $7.85-$15.00 | 5.50%-6.37% | 7.33%-15.0% | $90.92 |
| Dental | $7.85 | 5.44% | N/A | N/A |
| Healthcare | $40+ | 4.90% | 3.10% | N/A |
| Legal | $8.58-$9.21 | 5.20%-5.97% | 4.60%-5.09% | N/A |
| Finance | $3.46-$3.77 | 4.65%-8.33% | 2.55%-3.50% | N/A |
| Real Estate | $1.55-$2.53 | 8.43% | 3.28% | N/A |

### E-commerce Specific (Triple Whale 2025)
| Metric | Median | YoY Change |
|--------|--------|------------|
| CPA | $23.74 | +12.35% |
| CPM | $12.79 | +10.01% |
| ROAS | 3.68 | -10.03% |

Note: CTR improved across all 14 tracked industries while CVR declined in 13 of 14.

### Smart Bidding & Demand Gen (2025-2026)
| Metric | Value |
|--------|-------|
| Smart Bidding Exploration | 18% more unique query categories, 19% more conversions |
| Demand Gen video+image | 20% more conversions vs video-only |
| CTV ad spend share | 75% of YouTube ad spend now on CTV |

## Meta Ads Benchmarks

### By Objective (WordStream 2025, 1K campaigns)
| Objective | CTR | CPC | CVR | CPL |
|-----------|-----|-----|-----|-----|
| Traffic (all) | 1.71% | $0.70 | N/A | N/A |
| Leads (all) | 2.59% | $1.92 | 7.72% | $27.66 |

### ROAS Benchmarks
| Segment | ROAS |
|---------|------|
| All industries median | 2.19:1 |
| Retargeting | 3.61:1 |
| Advantage+ Sales | 4.52:1 |

### CPM by Industry
| Industry | CPM |
|----------|-----|
| Arts & Entertainment | $5.82 (lowest) |
| Most industries | $6-$8 |
| E-commerce | $12.50 |
| Local Services | $18.00 |
| Healthcare | $28.00 |
| B2B SaaS | $35.00 |
| Healthcare (highest) | $36.82 |
| Legal | $45.00 |
| Finance | $50.00 |

### CPC Trend
- January 2026: $0.85 (24% below prior January)
- November 2025 peak: $1.32 (Q4 surge)

### Andromeda & Advantage+ (2025-2026)
| Metric | Value |
|--------|-------|
| 25 diverse creatives | 17% more conversions at 16% lower cost |
| Creative Similarity Score >60% | Triggers retrieval suppression (Andromeda penalty) |
| Advantage+ Sales ROAS | 22% higher ROAS |
| Advantage+ Sales CPA | 11.7% CPA improvement |
| Creative fatigue lifespan | Compressed to 2-4 weeks (was 6-8 weeks) |

### Creative Fatigue Thresholds
| Signal | Warning | Fail |
|--------|---------|------|
| Frequency (prospecting) | >3 | >5 |
| Frequency (retargeting) | >8 | >12 |
| CTR decline over 14 days | N/A | >20% |
| Exposures before conversion drop (~45%) | 4 | N/A |
| TOF creative lifespan | 3-4 weeks | N/A |
| BOF creative lifespan | 6-7 weeks | N/A |

## LinkedIn Ads Benchmarks

| Metric | Benchmark |
|--------|-----------|
| Average CPC | $5-$7 globally; median $3.94 |
| Average CPM | $31-$38 |
| CTR (Sponsored Content) | 0.44%-0.65% |
| CTR (exceptional) | >1.0% |
| Average CPL | $60-$150+ |
| Lead Gen Form CVR | 13% (3.25× higher than landing pages) |
| Message Ads CTR | 3% (30% open rate) |
| Conversation Ads | 50-60% open rates, 2-5% CTR (far exceeds feed ad benchmarks of 0.3-0.5% CTR) |
| B2B ROAS | 113% ($1.13 per $1) |
| Document Ads engagement rate | 7.00% (14% YoY increase), leading all LinkedIn content formats |
| TLA CPC | $2.29-$4.14 (vs $13.23 standard, 2-5x cheaper) |
| TLA CTR | 1.7× higher than standard |
| Predictive Audiences | 21% CPL reduction |
| Min daily budget | $10/day |

### CPL by Industry
| Industry | CPL |
|----------|-----|
| Education | $64 |
| Media | $65 |
| Retail | $80 |
| Manufacturing | $100 |
| Finance | $100 |
| Software & IT | $125 |
| Healthcare | $125 |

### Cost Factors
- Senior decision-makers (VP/Director/C-suite): $6.40+ CPC
- North America premium: 40-50% above global averages
- CPC YoY trend: +8% (2025)
- Q3 highest CPC ($15.72); Q4/Q1 typically lower

## TikTok Ads Benchmarks

| Metric | Range | Average |
|--------|-------|---------|
| CPM | $3.21-$10 | ~$4.26 |
| CPC | $0.20-$2.00 | ~$1.00 |
| CTR | 0.5%-1.5% | ~0.84% |
| CVR | 0.3%-1.0% | ~0.46% |
| Engagement Rate | 5-16% | Far exceeds FB 0.09%, IG 1.22% |

### Format Comparison
| Format | CTR | CPA |
|--------|-----|-----|
| Spark Ads | ~3% | ~$60 |
| Standard In-Feed | ~2% | ~$100 |

### Spark Ads vs Non-Spark
| Metric | Spark Ads Impact |
|--------|-----------------|
| Completion rate | +30% |
| Engagement rate | +142% |
| CVR | +43% |
| CPM | -4% (cheaper) |

### Search Ads & Creative Lifecycle
- Search Ads: 20% conversion uplift when combined with In-Feed
- Creative lifespan: 7-10 days average (plan for high-volume creative rotation)

### Key Thresholds
- Minimum campaign budget: $50/day
- Minimum ad group budget: $20/day
- Learning phase exit: ~50 conversions in 7 days
- TikTok Shop CVR: >10% (vs 0.46-2.4% standard)
- CPM advantage: 40-60% cheaper than Meta

### Smart+ Performance
- Median ROAS: 1.41-1.67
- Adoption: 42% of US TikTok performance campaigns

## Microsoft Ads Benchmarks

| Metric | Value | vs Google |
|--------|-------|-----------|
| Average CPC | $1.20-$1.55 | 20-35% discount |
| Average CTR | 2.83-3.1% | Higher than Google ~2.0% |
| Copilot CTR | 73% higher | vs traditional search |
| Copilot CVR | 16% stronger | vs traditional search |
| Users click paid ads | 25% more often | vs Google users |
| Higher ROAS reported | 37% of advertisers | vs Google |

### LinkedIn Profile Targeting & Copilot
| Metric | Value |
|--------|-------|
| LinkedIn Profile Targeting CTR | 16% greater than standard |
| LinkedIn Profile Targeting CVR | 64% greater than standard |
| CPCs vs LinkedIn Ads directly | 30-70% cheaper |
| Copilot placement CTR | 73% higher than traditional search |

### Copilot Checkout (January 2026)
- Users discover, compare, and purchase within Copilot conversations
- 194% more likely to purchase when shopping intent is present
- Ads in Copilot must be clearly labeled

### User Demographics
- ~50% in top 25% household incomes
- 34% hold degrees
- 45-64 age group: 38% of searches
- US all-devices share: 8.78% (record)
- US desktop share: 16.75-17.58%
- With Yahoo/AOL partners: ~25% US desktop

## Apple Ads Benchmarks

### Overall Averages (SplitMetrics 2025)
| Metric | Average |
|--------|---------|
| TTR (Tap-Through Rate) | 9.7% |
| CR (Conversion Rate) | 66.2% |
| CPT (Cost Per Tap) | $2.25 |
| CPA (Cost Per Acquisition) | $3.76 |

### International Markets
- International markets deliver 3-5x better CPI than US

### Category Benchmarks (CPT)
| Category | CPT Range |
|----------|-----------|
| Games | $0.50-$1.00 |
| Health | $1.50-$3.00 |
| Finance | $2.00-$5.00 |

## ROAS Benchmarks by Industry (Cross-Platform)

| Industry | Google | Meta | LinkedIn | TikTok |
|----------|--------|------|----------|--------|
| E-commerce | 3.68 | 2.19-4.52 (ASC) | N/A | 1.41-1.67 |
| B2B SaaS | N/A | N/A | 1.13 | N/A |
| Legal | 3.0 | N/A | N/A | N/A |
| Finance | 3.5 | N/A | N/A | N/A |
| Healthcare | 2.8 | N/A | N/A | N/A |
| Local Services | 5.0 | N/A | N/A | N/A |

## Landing Page Benchmarks

| Metric | Value |
|--------|-------|
| Mobile traffic share | 82.9% |
| 1s load → CVR vs 5s load | 3× higher |
| 1s delay | -7% conversions |
| Median CVR across industries | 6.6% |
| Top 10% CVR | 20%+ |
| QS landing page high → CPC impact | 50% discount |
| QS landing page low → CPC impact | 400% extra |

## Minimum Viable Ad Budgets

| Platform | Minimum Monthly | Rationale |
|----------|----------------|-----------|
| Google Ads | $1,000+ | Need 15+ conversions/month for Smart Bidding |
| Meta Ads | $600-$800 | Need 50 conv/week per ad set for learning |
| LinkedIn Ads | $3,000+ | High CPCs ($5-$35) require scale |
| TikTok Ads | $300+ | Low CPMs but need creative volume |
| Microsoft Ads | 20-30% of Google budget | Proportional to search volume |
