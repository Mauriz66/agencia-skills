---
name: ads-budget
description: "Budget allocation and bidding strategy review across all ad platforms. Evaluates spend distribution, bidding strategy appropriateness, scaling readiness, and identifies campaigns to kill or scale. Uses 70/20/10 rule, 3x Kill Rule, and 20% scaling rule. Use when user says budget allocation, bidding strategy, ad spend, ROAS target, media budget, or scaling."
user-invokable: false
---

<!-- Updated: 2026-04-13 | v1.5 -->

# Budget Allocation & Bidding Strategy

## Process

1. Collect budget and performance data across all active platforms
2. Read `references/budget-allocation.md` for allocation framework
3. Read `references/bidding-strategies.md` for strategy decision trees
4. Read `references/benchmarks.md` for CPC/CPA benchmarks
5. Read `references/scoring-system.md` for health score algorithm
6. **Validate**: confirm spend data covers ≥14 days before evaluating kill/scale decisions
7. Evaluate budget allocation, bidding strategy, and scaling readiness
8. **Validate**: verify kill list candidates have sufficient data (≥20 clicks or ≥$100 spend) before recommending pause
9. Generate recommendations with kill list and scale list

## Budget Allocation Framework

### 70/20/10 Rule
- **70%** on proven channels (consistent ROAS/CPA targets met)
- **20%** on scaling channels (showing promise, need more data)
- **10%** on testing channels (new platforms, audiences, creatives)

### Platform Selection Matrix

| Business Type | Primary | Secondary | Testing |
|---------------|---------|-----------|---------|
| SaaS B2B | Google Search, LinkedIn | Meta, YouTube | TikTok, Microsoft |
| E-commerce | Google Shopping, Meta | TikTok, YouTube | Microsoft, LinkedIn |
| Local Service | Google Search, Google LSA | Meta | Microsoft, YouTube |
| B2B Enterprise | LinkedIn, Google Search | Meta | Microsoft, TikTok |
| Info Products | Meta, YouTube | Google Search | TikTok |
| Mobile App | Meta, Google UAC | TikTok | Apple Ads |
| Real Estate | Google Search, Meta | YouTube | Microsoft |
| Healthcare | Google Search | Meta | Microsoft, YouTube |
| Finance | Google Search, Meta | LinkedIn | Microsoft |
| Agency (clients) | Varies by client | N/A | N/A |

### Budget Sufficiency Rules

| Platform | Minimum Daily | Learning Phase Budget |
|----------|--------------|----------------------|
| Google Search | $20/day | Sufficient for 15+ conv/month |
| Google PMax | $50/day | Sufficient for algorithm optimization |
| Meta | $20/day per ad set | ≥5x target CPA per ad set |
| LinkedIn | $50/day Sponsored Content | 15+ conversions/month |
| TikTok | $50/day campaign, $20/day ad group | ≥50x target CPA per ad group |
| Microsoft | No strict minimum | Sufficient for stable delivery |

## Bidding Strategy Evaluation

### Google Ads Bidding Decision Tree

```
Start
├─ <30 conversions/month?
│  └─ Use Maximize Clicks (cap CPC at benchmark)
│     └─ When >30 conv/month → Maximize Conversions
├─ 30-50 conversions/month?
│  └─ Use Maximize Conversions
│     └─ When stable CPA → Target CPA
├─ >50 conversions/month?
│  └─ Use Target CPA
│     └─ When revenue tracking → Target ROAS
└─ Revenue tracking active + >50 conv/month?
   └─ Use Target ROAS
```

### Meta Ads Bidding
- **Lowest Cost (default)**: best for volume, may have CPA variance
- **Cost Cap**: sets CPA ceiling, may reduce volume
- **Bid Cap**: maximum bid per auction, most control
- **ROAS Goal**: target return on ad spend
- **CBO vs ABO**: CBO for proven campaigns, ABO for testing

### LinkedIn Bidding
- **Cost Per Send (CPS)**: for Message Ads
- **Manual CPC**: recommended starting point for cost control
- **Cost Cap**: efficiency at scale with predictable CPA
- **Maximum Delivery**: highest volume, most expensive. Use only for scale with established data
- **Target Cost**: for predictable CPA

### TikTok Bidding
- **Lowest Cost**: maximize conversions within budget (volume)
- **Cost Cap**: set maximum CPA (efficiency)
- **Bid Cap**: maximum bid per impression
- Budget ≥50x CPA per ad group for learning phase exit

### Microsoft Bidding
- Mirror Google strategy but bid 20-35% lower
- Manual CPC for low-volume campaigns (Enhanced CPC deprecated on Google March 2025; verify Microsoft availability before recommending)
- Target CPA / Target ROAS for automated (requires 15+ conversions/30 days)

## v1.5 Bidding Innovations

### Google AI Max for Search
- 14% conversion lift in early testing
- Requires strong negative keyword lists (AI Max casts a wider net)
- DSA likely consolidated into AI Max by Q2 2026
- Best for: accounts with mature conversion tracking and keyword history

### TikTok Smart+ Modular Control (2025)
- Lock targeting, creative, budget, or placement independently (mix of manual and AI)
- ROAS performance: 1.41-1.67x in early adopter data
- Replaces all-or-nothing automation approach
- Best for: advertisers wanting partial AI control without full black-box

### Apple Ads Maximize Conversions
- GA: February 26, 2026. AI-powered auto-bidder for Apple Ads
- Target CPA based on weekly average (not per-conversion)
- Daily budget must be >=5x target CPA for stable performance
- Two-week learning phase required; avoid changes during learning
- Currently supports installs only (not post-install events)

### Meta Advantage+ Bidding
- Automatic optimization across all placements within Advantage+ Sales campaigns
- Budget automatically shifts to highest-performing placements in real time
- Best combined with broad targeting and high creative volume

## Scaling Assessment

### Ready to Scale (Green Light)
- CPA consistently below target for 2+ weeks
- ≥50 conversions per week (learning phase exited)
- CTR stable or improving
- ROAS above target
- No creative fatigue signals

### 20% Rule
Never increase budget by more than 20% at a time:
- Week 1: $100/day → $120/day
- Week 2: $120/day → $144/day
- Week 3: $144/day → $173/day
- Monitor 3-5 days after each increase for performance stability

### Scaling Methods
1. **Vertical**: increase budget on winning campaigns (20% rule)
2. **Horizontal**: duplicate winning campaigns to new audiences
3. **Platform expansion**: add budget on new platforms
4. **Geographic expansion**: test new markets/regions
5. **Format expansion**: test new ad formats on same platform

## Kill List Assessment

### 3x Kill Rule
- Any campaign/ad group with CPA >3x target → **flag for pause**
- Review spend in last 14 days with no conversions → **flag for pause**
- Creative with CTR >50% below platform benchmark → **flag for creative kill**

### Kill Decision Framework
| Scenario | Data Required | Action |
|----------|---------------|--------|
| CPA >3x target | ≥7 days data, ≥20 clicks | Pause immediately |
| No conversions | ≥$100 spend or ≥50 clicks | Pause and diagnose |
| CTR <50% of benchmark | ≥1,000 impressions | Kill creative, test new |
| ROAS <50% of target | ≥14 days data | Reduce budget 50% or pause |

## MER (Marketing Efficiency Ratio)

```
MER = Total Revenue / Total Marketing Spend
```

- Assess blended efficiency across all platforms
- Target MER varies by business: 3x-10x depending on margins
- Use MER to evaluate overall health, not just per-platform ROAS
- Incrementality testing recommended for MER accuracy

## Output

### Budget & Bidding Assessment

```
Budget Allocation Health

Allocation Strategy:  ████████░░  XX/100
Bidding Strategies:   ██████████  XX/100
Scaling Readiness:    ███████░░░  XX/100
Budget Sufficiency:   █████░░░░░  XX/100
```

### Deliverables
- `BUDGET-STRATEGY-REPORT.md`: Full allocation and bidding analysis
- Current vs recommended budget split (pie chart data)
- Bidding strategy recommendations per platform/campaign
- Scale list: campaigns ready for more budget
- Kill list: campaigns/ad groups to pause immediately
- MER analysis and trend
- Quick Wins for immediate budget optimization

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


## Arquivo: references/bidding-strategies.md

# Bidding Strategy Decision Trees

<!-- Updated: 2026-04-13 | v1.5 -->
<!-- Sources: Google Research PDF 2, Claude Research, Gemini Research -->

## Google Ads Bidding Decision Engine

### Strategy Selection Flow

```
START → How many conversions in last 30 days?

┌─ < 15 conversions ──────────────────────────┐
│  → Maximize Clicks (cold start)             │
│  → Set Max CPC = Target_CPA / (CVR × 1.5)  │
│  → Learning: 3-5 days                       │
│  → Monitor until 15+ conversions achieved    │
│  → OR use Manual CPC if full control needed  │
│  → NOTE: eCPC fully removed March 2025       │
└──────────────────────────────────────────────┘

┌─ 15-29 conversions ─────────────────────────┐
│  → Maximize Conversions (uncapped)          │
│  → Learning: 7-14 days                      │
│  → Transition when CPA SD < 20% over 14d   │
│  → THEN switch to Target CPA               │
└──────────────────────────────────────────────┘

┌─ 30+ conversions, NO dynamic values ────────┐
│  → Target CPA                               │
│  → Strict: 30+ (Google says 15, but 30+     │
│    for reliable performance, 50+ ideal)      │
│  → Set at: 1.1x-1.2x historical CPA        │
│  → Adjust: Max 10% change every 14 days     │
│  → Never lower by more than 15% at once     │
└──────────────────────────────────────────────┘

┌─ 50+ conversions WITH dynamic values ───────┐
│  → Target ROAS                              │
│  → Requires dynamic conversion values        │
│  → Set at: EXACT historical ROAS            │
│  → Formula: Bid = P(conv) × Value × 1/tROAS│
│  → Adjust: Same rules as tCPA              │
└──────────────────────────────────────────────┘

### Smart Bidding Exploration (Google, 2025+)

Allows flexible ROAS targets to discover new traffic. Delivers 18% more
unique search query categories + 19% more conversions.

- **How it works**: Algorithm temporarily relaxes ROAS constraints to
  enter auctions it would normally skip, testing new user segments
- **When to enable**: Stable tROAS campaigns with 50+ conversions/month
  seeking incremental growth beyond current query coverage
- **When to avoid**: Tight-margin accounts or campaigns already spending
  full budget (exploration adds volume, not just efficiency)
- **Available on**: Target ROAS bid strategies only

### AI Max for Search (Google, 2025+)

AI Max for Search layers broad match + keywordless targeting on existing
Search campaigns. 14% avg conversion lift. DSA likely consolidated into
AI Max Q2 2026. Requires strong negative keyword lists.

- **How it works**: Automatically expands keyword coverage using AI to
  match user intent beyond exact keyword matches
- **When to enable**: Established Search campaigns with healthy conversion
  volume and comprehensive negative keyword lists
- **When to avoid**: Low-budget campaigns without negative keyword hygiene;
  accounts with strict brand safety requirements
- **Migration note**: Begin migrating DSA campaigns to AI Max before Q2 2026

┌─ Brand Protection campaigns ────────────────┐
│  → Target Impression Share                  │
│  → Target: 95-100% on brand keywords        │
│  → No conversion data requirement           │
│  → Search only (not available elsewhere)     │
└──────────────────────────────────────────────┘

SPECIAL CASES:
- PMax: Always uses Maximize Conversions or Maximize Conv Value
- Demand Gen: Supports Target CPC (new), tCPA, tROAS, Max Clicks
- Display Pay per Conversion: Eligibility required
```

### Attribution Model (Google)
- **DDA (Data-Driven Attribution) is now MANDATORY default** (September 2025)
- Only two models remain: DDA and Last Click
- All rule-based models deprecated (first-click, linear, time decay, position-based)
- No minimum data threshold for DDA
- Impact on bidding: DDA distributes conversion credit across touchpoints, affecting Smart Bidding signals

### Portfolio Bid Strategies

When to use portfolios:
- Multiple campaigns each with <15 conv, but combined >30
- Need cross-campaign budget optimization
- **CPC Cap Hack**: Only way to set max CPC bid on tCPA/tROAS

Rules:
- Minimum 3 campaigns per portfolio for meaningful data
- Group campaigns with similar target CPAs/ROAS
- Never mix brand and non-brand in same portfolio

### Transition Triggers (Google)

| From | To | Trigger |
|------|----|---------|
| Maximize Clicks | Maximize Conversions | 15+ conversions in 30 days |
| Maximize Conversions | Target CPA | CPA SD <20% over 14 days + 30+ conv |
| Target CPA | Target ROAS | 50+ conv + dynamic values available |
| Manual CPC | Maximize Clicks | Ready to test automation |
| Any | Target Impression Share | Brand protection need identified |

---

## Meta Ads Bidding Decision Engine

### Auction Formula

```
Total Value = Bid × Estimated Action Rate + User Value
```

### Strategy Selection

```
DEFAULT (90% of campaigns):
  → Lowest Cost (no cap)
  → Best for: Most campaigns, volume maximization
  → Risk: CPA can spike during high-competition (Q4)

IF need cost predictability:
  → Cost Cap
  → Set at: 1.2x - 1.5x target CPA
  → Best for: Scaling with margin protection
  → Risk: Under-delivery if cap too aggressive

IF need strict cost control:
  → Bid Cap
  → Set at: 2x - 3x target CPA
  → Best for: Experienced advertisers with clear unit economics
  → Risk: Significant under-delivery if too low

IF e-commerce with revenue tracking:
  → ROAS Goal
  → Best for: Advantage+ Sales Campaigns
  → Requires: Purchase event + dynamic values

IF high-value diverse products:
  → Highest Value
  → Prioritizes high-value conversions
  → Best for: Wide AOV range
```

### Andromeda Context

Under Andromeda, creative diversity matters more than bid strategy.
Focus budget on creative testing, not micro-optimizing bids.

### CBO vs ABO Decision

```
IF daily_budget < $100:
  → ABO (manual control for testing)

IF daily_budget $100-$500:
  → Test both; CBO if similar audiences, ABO if diverse

IF daily_budget > $500:
  → CBO (Advantage+ Campaign Budget)
  → Let Meta optimize distribution

NOTE: Advantage+ Sales/Leads auto-enable CBO
```

### Learning Phase Rules

**Exit criteria:** 50 conversions per week per ad set

**Reset triggers (avoid during learning):**
- Budget change >20%
- Any targeting change
- Creative edit (even text)
- Bid strategy change
- Pausing >7 days

**If "Learning Limited":**
1. Broaden audience
2. Increase budget
3. Switch to higher-funnel event (AddToCart instead of Purchase)
4. Consolidate ad sets
5. Ensure daily budget ≥5× target CPA

---

## LinkedIn Ads Bidding

### Strategy Selection

```
Sponsored Content:
  → Start with Manual CPC for cost control (recommended default)
  → Test automated bidding only with established data
  → Maximum Delivery is the most expensive option
  → Minimum daily budget: $10/day (recommend $50+)

Message Ads:
  → CPS (Cost Per Send): bid aggressively
  → Frequency cap: 1 per 30-45 days per user
  → Win the auction for limited inbox slot

Lead Gen Forms:
  → Lowest Cost or Manual CPC
  → 13% CVR benchmark (3.25× landing pages)

Conversation Ads:
  → CPS: similar to Message Ads
  → 10-12% CTR benchmark

TLA (Thought Leader Ads):
  → Allocate ≥30% budget
  → CPC $2.29-$4.14 (vs $13.23 standard)

Accelerate Campaigns:
  → AI-powered end-to-end
  → 42% lower CPA, 21% lower CPL
```

---

## TikTok Ads Bidding

### Strategy Selection

```
DEFAULT:
  → Lowest Cost (volume maximization)
  → Most common, good starting point

IF margin protection needed:
  → Cost Cap
  → Set target CPA, system tries to stay near

IF strict cost control needed:
  → Bid Cap
  → Controls maximum bid per auction (not average CPA)
  → Set at 2-3x target CPA initially
  → Best for: retargeting, competitive niches (Q4/BFCM)
  → Risk: significant under-delivery if set too aggressively

IF Smart+ campaign:
  → Modular automation (choose per module)
  → Up to 30 ad groups, 50 creatives per asset group
  → Smart+ now supports modular control (2025). Lock
    targeting/creative/budget/placement independently
    while automating others

GMV Max (TikTok Shop):
  → Default/only for Shop campaigns (July 2025)
  → Optimizes for Gross Merchandise Value
```

### Budget Rules
- Campaign minimum: $50/day
- Ad group minimum: $20/day
- Budget should be ≥50× target CPA per ad group (provides sufficient learning room)
- Learning phase: ~50 conversions in 7 days

---

## Microsoft Ads Bidding

### Strategy Selection

```
IF importing from Google:
  → Match Google bid strategy
  → Validate settings transferred correctly
  → Adjust targets (typically 20-35% lower CPC on Bing)

IF native campaign:
  → Same strategy framework as Google
  → Lower CPC targets (expect $1.20-$1.55 avg)
  → Enable Copilot placement for PMax

PMax on Microsoft:
  → Enable "Target New Customers" (Beta 2026)
  → Copilot chat placement: 73% higher CTR
  → LinkedIn profile targeting (unique)
```

---

## Apple Ads Bidding

### Maximize Conversions (GA Feb 26, 2026)

AI-powered auto-bidder using Search Match. Currently only optimizes for installs.

```
Strategy Selection:
  → Maximize Conversions (recommended for most campaigns)
  → Target CPA (weekly average target) replaces CPA Cap (being deprecated)
  → Daily budget >= 5x target CPA
  → Two-week learning period before evaluating performance

Key Rules:
  → Set realistic target CPA based on historical install cost
  → Avoid budget or target changes during the 2-week learning period
  → Currently only optimizes for installs (not post-install events)
  → Pair with strong Search Match negative keywords to control relevance
```

---

## Cross-Platform Bidding Red Flags

| Red Flag | Severity | Platform | Action |
|----------|----------|----------|--------|
| Broad Match + Manual CPC | Critical | Google | Switch to Smart Bidding or Exact Match |
| tCPA <50% of actual CPA | Critical | Google | Unrealistic target; set at 1.1-1.2× historical |
| Smart Bidding with <15 conv/month | High | Google | Use Manual CPC or Maximize Clicks |
| >50% ad sets "Learning Limited" | Critical | Meta | Consolidate, broaden audience, increase budget |
| Cost Cap below historical CPA | High | Meta | Set at 1.2-1.5× target, not below |
| Daily budget <5× CPA | High | Meta | Increase budget or switch to higher-funnel event |
| Budget < $50/day campaign | High | TikTok | Increase to minimum or consolidate |
| No negative keywords with Broad Match | Critical | Google | Add themed negative lists immediately |
| No Portfolio strategy for low-vol campaigns | Medium | Google | Group <15 conv campaigns into portfolio |


## Arquivo: references/budget-allocation.md

# Budget Allocation & Scaling Framework

<!-- Updated: 2026-02-10 -->
<!-- Sources: Google Research PDF 2, Claude Research, Gemini Research -->

## Platform Selection Matrix by Business Type

| Business Type | Platform 1 | Platform 2 | Platform 3 | Other | Min Monthly | Primary KPI | Time to Profit |
|--------------|------------|------------|------------|-------|-------------|-------------|---------------|
| SaaS B2B | Google 35-45% | LinkedIn 30-40% | Meta 15-25% | YouTube 10% | $5,000 | Pipeline ROI, LTV:CAC | 3-6 months |
| E-commerce DTC | Meta 50-68% | Google PMax 23-30% | TikTok 5-15% | Email 5% | $3,000 | ROAS, MER, POAS | 0-2 months |
| Local Service | Google LSA/Search 60% | Meta 30% | Bing 10% | N/A | $1,500 | Cost Per Lead/Booking | 1 month |
| B2B Enterprise | LinkedIn 39-60% | Google 20-35% | ABM Display 15-20% | Programmatic 11% | $10,000 | Pipeline, SQLs | 6-12 months |
| Info Products | YouTube 40% | Meta 40% | Email 20% | N/A | $2,000 | ROAS, Webinar CPL | 1-3 months |
| Mobile App | Apple Search 30% | Google App 30% | Meta/TikTok 40% | N/A | $5,000 | CPI, LTV, D7 Retention | 3-6 months |
| Real Estate | Meta Lead Forms 50% | Google Search 40% | LinkedIn 10% | N/A | $2,500 | Cost Per Lead | 2-4 months |
| Healthcare | Google Search 55% | Meta 20% | Microsoft 10% | YouTube/Display 15% | $4,000 | Cost Per Patient | 2-5 months |
| Finance/Fintech | Google Search 40-50% | LinkedIn 20-30% | Meta 15% | YouTube/Display 10% | $8,000 | CAC, LTV:CAC | 4-8 months |
| Agency (Own) | LinkedIn 50% | Meta 30% | Google 20% | N/A | $1,500 | Cost Per Lead | 1-3 months |
| B2C / DTC | Meta 50% | Google 20% | TikTok 30% | N/A | $2,000 | ROAS, CAC | 1-3 months |

## Budget Distribution Rule: 70/20/10

```
70% → Proven performers (campaigns with established positive ROAS/CPA)
20% → Promising growth (campaigns showing traction, need scale)
10% → Experiments (new platforms, audiences, formats)
```

## Scaling Decision Tree

### 20% Rule (Scale Up)
```
IF actual_CPA < target_CPA by > 10%
AND conversions_last_7d >= learning_threshold
AND campaign NOT in learning phase
THEN increase budget by 20%
→ Wait 3-5 days before next increase
→ Never increase more than 20% at once on Meta (triggers learning reset)
```

### 3× Kill Rule (Pause)
```
IF spend > 3× target_CPA
AND conversions == 0
THEN pause ad/ad set/campaign immediately
→ Review: creative, targeting, landing page, tracking
→ Don't restart without changes
```

### Decreasing Returns Detection
```
IF CPA increased > 15% after last budget increase
THEN roll back to previous budget level
→ Wait 7 days
→ Try horizontal scaling instead (new audiences, platforms)
```

### Saturation Signals
| Platform | Signal | Threshold | Action |
|----------|--------|-----------|--------|
| Google | Impression Share | >80% | Diminishing returns; diversify |
| Meta | Frequency (7-day) | >4.0 | Audience exhausted; refresh creative or expand |
| TikTok | Frequency | >3.0 | Creative fatigue; replace assets |
| LinkedIn | Audience penetration | >50% | Audience exhausted; expand targeting |

## Marketing Efficiency Ratio (MER)

```
MER = Total Revenue / Total Ad Spend (all platforms combined)
```

| Business Type | Healthy MER | Excellent MER | Danger Zone |
|--------------|-------------|---------------|-------------|
| E-commerce | 3.0-5.0 | >5.0 | <2.0 |
| SaaS | Use LTV:CAC (3:1 target) | >4:1 | <2:1 |
| Lead Gen | Revenue/Lead × CVR / CPL | N/A | <1.5 |

**Why MER over ROAS:**
- ROAS is platform-reported (overclaims by 20-40%)
- MER captures true business economics
- Cross-platform; not inflated by attribution overlap

## Seasonality Adjustments

### Q4 (October-December)
- CPMs increase 30-50%
- Reduce ROAS targets by 20%
- Front-load creative testing in September
- Increase budgets 40-60% for Black Friday / Cyber Monday
- Meta: Advantage+ Sales performs best during peaks

### Q1 (January-March)
- CPMs decrease 20-30% post-holiday
- Best time for new campaign testing
- Aggressive customer acquisition (lower competition)
- Meta Jan 2026 CPC: $0.85 (24% below prior January)

### Q2 (April-June)
- Steady CPMs, good testing window
- Mother's Day / Father's Day spikes for retail

### Q3 (July-September)
- LinkedIn CPC peaks in Q3 ($15.72 average)
- Back-to-school surge for education
- Good time to build retargeting pools for Q4

## Incrementality Testing (Geo-Lift)

### Setup
- Duration: 2-4 weeks minimum
- Holdout: 10% of geographic regions (matched pairs)
- Method: Compare conversion rates exposed vs holdout
- Statistical significance: p < 0.05

### Tools
- Meta: Robyn (R-based, open source), best for ~80% of orgs
- Google: Meridian (Python, Bayesian, geo-level)
- Advanced: PyMC-Marketing (fully customizable)
- Budget: Significant; allocate 10% of monthly spend for testing

### Post-Purchase Surveys
- Fill ~30% of attribution gap that digital tracking misses
- Question: "How did you first hear about us?"
- Implement on order confirmation page
- Weight responses against platform-reported data

## Minimum Viable Budgets

| Platform | Minimum Monthly | Rationale |
|----------|----------------|-----------|
| Google Ads | $1,000 | 15+ conv/month minimum for Smart Bidding |
| Meta Ads | $600-$800 | 50 conv/week/ad set × $CPA |
| LinkedIn Ads | $3,000 | High CPCs; $10/day minimum × multiple campaigns |
| TikTok Ads | $300 | $50/day campaign min × creative testing needs |
| Microsoft Ads | $200-$300 | 20-30% of Google budget |

## Cross-Platform Attribution Hierarchy

```
Source of Truth (best → worst):
1. CRM Data (actual revenue, closed deals, LTV)
2. MER (total revenue / total ad spend)
3. Post-Purchase Surveys ("How did you hear about us?")
4. Google Analytics 4 (cross-channel, multi-touch)
5. Platform-Reported Data (always overclaims 20-40%)

RULE: Never trust platform-reported ROAS alone.
Always cross-reference with ≥2 other data sources.
```


## Arquivo: references/scoring-system.md

# Ad Account Audit Scoring System

<!-- Updated: 2026-04-13 | v1.5: updated check counts, cross-platform checks, ID convention -->
<!-- Sources: Google Research PDF 1, Claude Research, Gemini Research, 2026 Platform Research -->

## Check ID Convention

- **Sequential IDs** (G01, M01, L01, T01, MS01): Original v1.0 checks
- **Hyphenated IDs** (G-AI1, M-AN1, L-CRM1, T-SR1, MS-SI1, X-PI1): v1.5+ additions
- **Platform prefixes**: G = Google, M = Meta, L = LinkedIn, T = TikTok, MS = Microsoft, ASA = Apple, X = Cross-platform

## Weighted Scoring Algorithm

```
S_total = Σ(C_pass × W_sev × W_cat) / Σ(C_total × W_sev × W_cat) × 100
```

- `C_pass` = check passed (1) or failed (0); WARNING = 0.5
- `W_sev` = severity multiplier of the individual check
- `W_cat` = category weight for that platform
- Result: 0-100 Health Score

## Severity Multipliers

| Severity | Multiplier | Criteria |
|----------|-----------|----------|
| Critical | 5.0 | Immediate revenue/data loss risk. Remediation urgent. |
| High | 3.0 | Significant performance drag. Fix within 7 days. |
| Medium | 1.5 | Optimization opportunity. Fix within 30 days. |
| Low | 0.5 | Best practice, minor impact. Nice to have. |

## Scoring Per Check Item

| Result | Points Earned |
|--------|--------------|
| PASS | Full severity × category weight |
| WARNING | 50% of full points |
| FAIL | 0 points |
| N/A | Excluded from total possible |

## Category Weights by Platform

### Google Ads
| Category | Weight | Rationale |
|----------|--------|-----------|
| Conversion Tracking | 25% | Foundation for all optimization; Enhanced Conv + Consent Mode V2 + CTV tracking (12 checks) |
| Wasted Spend / Negatives | 20% | Direct money leak; search terms, negative lists (8 checks) |
| Account Structure | 15% | Campaign organization, brand/non-brand separation (12 checks) |
| Keywords & Quality Score | 15% | QS as diagnostic, not KPI; keyword-ad alignment (8 checks) |
| Ads & Assets | 15% | RSA strength, PMax assets, AI Max, Demand Gen (12 checks + PMax 6 + AI/DG 4) |
| Settings & Targeting | 10% | Location, network, audiences, landing pages (12 checks) |

### Meta Ads
| Category | Weight | Rationale |
|----------|--------|-----------|
| Pixel / CAPI Health | 30% | 87% of advertisers have poor EMQ; foundational signal (10 checks) |
| Creative (Diversity & Fatigue) | 30% | Andromeda makes creative the #1 targeting lever (12 checks) |
| Account Structure | 20% | Learning phase, Advantage+ Sales, consolidation (18 checks) |
| Audience & Targeting | 20% | Overlap, exclusions, Advantage+ Audience (6 checks) |
| Andromeda & Platform Changes | N/A | v1.5 checks scored within above categories (4 checks) |

### LinkedIn Ads
| Category | Weight | Rationale |
|----------|--------|-----------|
| Technical Setup | 25% | Insight Tag + CAPI essential for B2B attribution (2 checks) |
| Audience Quality | 25% | LinkedIn's targeting precision is its differentiator (7 checks) |
| Creative & Formats | 20% | TLA + format diversity; video efficiency varies (4 checks) |
| Lead Gen Forms | 15% | 13% CVR (3.25x landing pages); CRM integration (2 checks) |
| Bidding & Budget | 15% | Manual CPC first for cost control (2 checks) |
| CRM & Compliance | 10% | v1.5: CRM revenue attribution, EU messaging compliance (2 checks) |

### TikTok Ads
| Category | Weight | Rationale |
|----------|--------|-----------|
| Creative Quality | 30% | Native-feel content is #1 success factor (10 checks) |
| Technical Setup | 25% | Pixel + Events API Gateway + ttclid passback (2 checks) |
| Bidding & Learning | 20% | 50 conv/week to exit learning; budget sufficiency (3 checks) |
| Structure & Settings | 15% | Smart+ modular control, Search Toggle, Shop integration (6 checks) |
| Performance | 10% | CTR, CPA, completion rate benchmarks (3 checks) |
| Search, Commerce & Tracking | N/A | v1.5 checks scored within above categories (3 checks) |

### Microsoft Ads
| Category | Weight | Rationale |
|----------|--------|-----------|
| Technical Setup | 25% | UET tag, import validation, Enhanced Conv (3 checks) |
| Syndication & Bidding | 20% | Partner network control (High severity), Copilot placement (4 checks) |
| Structure & Audience | 20% | LinkedIn targeting (16% CTR lift), campaign structure (3 checks) |
| Creative & Extensions | 20% | Multimedia, Video (9:16 Apr 2025), Action/Filter Link (5 checks) |
| Settings & Performance | 15% | CPC advantage tracking, conversion rate comparison (5 checks) |
| Import Safety, Compliance & Video | N/A | v1.5: scheduled imports, Consent Mode, CTV, video (4 checks) |

## Grading Thresholds

| Grade | Score | Label | Action Required |
|-------|-------|-------|-----------------|
| A | 90-100 | Excellent | Minor optimizations only |
| B | 75-89 | Good | Some improvement opportunities |
| C | 60-74 | Needs Improvement | Notable issues need attention |
| D | 40-59 | Poor | Significant problems present |
| F | <40 | Critical | Urgent intervention required |

## Quick Wins Logic

```
IF severity == "Critical" OR severity == "High"
AND estimated_remediation_time < 15 minutes
THEN flag as "Quick Win"
PRIORITY: Quick Wins sorted by (severity × estimated_impact) DESC
```

Quick Win examples:
- Enable Enhanced Conversions (Critical, 5 min)
- Turn on Search Ads Toggle in TikTok (High, 2 min)
- Add negative keyword lists (Critical, 10 min)
- Fix location targeting method (Critical, 2 min)
- Enable Advantage+ Placements (Medium, 2 min)

## Weighting Rationale

Category weights are calibrated for paid advertising accounts where conversion tracking infrastructure is the highest-impact factor (25-30% weight across platforms). This differs from generic scoring systems because:
- Broken tracking invalidates all optimization decisions downstream
- Creative and targeting quality follow tracking in priority
- Settings and compliance are important but have lower direct revenue impact
- Weights sum to 100% per platform, enabling direct cross-platform comparison

The grading thresholds (A=90-100, B=75-89, C=60-74, D=40-59, F=<40) use wider bands than academic-style scoring because ad account health is typically distributed lower; a score of 75+ represents genuinely well-managed accounts.

---

## Cross-Platform Checks (v1.5)

These checks apply across all platforms during full audits:

| ID | Check | Severity | Description |
|----|-------|----------|-------------|
| X-PI1 | Privacy infrastructure completeness | Critical | Consent Mode V2 (Google/MS) + CAPI (Meta) + Events API (TikTok) + AdAttributionKit (Apple). Without proper signals, no optimization works |
| X-CD1 | Creative diversity audit | High | Andromeda, Smart+, and PMax all use creative signals for targeting. Flag accounts with <5 genuinely distinct creative concepts |
| X-RF1 | Platform-appropriate refresh cadence | High | TikTok 7-10d, Meta 14-21d, LinkedIn 4-6w, Google/MS 8-12w. Flag overdue refreshes |

Cross-platform checks are scored at 100% weight in the aggregate score (not within any single platform).

---

## Total Check Counts (v1.5)

| Platform | v1.0 | v1.5 | Change |
|----------|------|------|--------|
| Google | 74 | 80 | +6 (AI Max, Demand Gen, CTV, PMax negatives) |
| Meta | 46 | 50 | +4 (Andromeda, attribution, Incremental, Threads) |
| LinkedIn | 25 | 27 | +2 (CRM, EU compliance) |
| TikTok | 25 | 28 | +3 (Search, GMV Max, Events API) |
| Microsoft | 20 | 24 | +4 (imports, Consent Mode, CTV, video) |
| Cross-platform | 0 | 3 | +3 (privacy, creative diversity, refresh cadence) |
| **Total** | **190** | **212** | **+22 new checks** |

Note: Apple and YouTube checks are scored within their respective SKILL.md files, not in the reference audit checklists.

---

## Cross-Platform Aggregate Score

When auditing multiple platforms, calculate per-platform scores then aggregate:

```
Aggregate Score = Σ(Platform_Score × Platform_Budget_Share)

Example: Google (82) × 40% + Meta (71) × 35% + LinkedIn (90) × 25%
       = 32.8 + 24.85 + 22.5 = 80.15 → Grade B
```
