---
name: ads-meta
description: "Meta Ads deep analysis covering Facebook and Instagram advertising. Evaluates 50 checks across Pixel/CAPI health, creative diversity and fatigue, account structure, and audience targeting. Includes Advantage+ assessment. Use when user says Meta Ads, Facebook Ads, Instagram Ads, Advantage+, or Meta campaign."
user-invokable: false
---

# Meta Ads Deep Analysis

## Andromeda AI Engine

Meta's Andromeda AI engine (Oct 2025) filters ads using 10,000x more complex models.
Creative diversity is now the #1 performance lever. Ads with Similarity Score >60%
get retrieval suppression. The algorithm clusters near-identical creatives and limits
their delivery. 100 minor variations perform no better than 10. Prioritize genuinely
distinct concepts, angles, and formats over volume of similar variants.

## Process

1. Collect Meta Ads data (Ads Manager export, Events Manager screenshot, EMQ scores)
2. Read `references/meta-audit.md` for full 50-check audit
3. Read `references/benchmarks.md` for Meta-specific benchmarks
4. Read `references/scoring-system.md` for weighted scoring
5. Evaluate all applicable checks as PASS, WARNING, or FAIL
6. Calculate Meta Ads Health Score (0-100)
7. Generate findings report with action plan

## What to Analyze

### Pixel / CAPI Health (30% weight)
- Meta Pixel installed and firing on all pages
- Conversions API (CAPI) active (30-40% data loss without it post-iOS 14.5)
- Event deduplication configured (event_id matching, ≥90% dedup rate)
- Event Match Quality (EMQ) ≥8.0 for Purchase event
- All standard events configured (ViewContent, AddToCart, Purchase, Lead)
- Custom conversions created for non-standard events
- Aggregated Event Measurement (AEM) configured for iOS
- Domain verification completed
- Server-side events include customer_information parameters
- Pixel fires with correct currency and value parameters

### Creative (30% weight)
- ≥3 creative formats active (image, video, carousel, collection)
- ≥5 creatives per ad set (Meta recommendation)
- Creative fatigue detection: CTR drop >20% over 14 days = FAIL
- Video creative: 15s max for Stories/Reels, 30s max for Feed
- UGC/testimonial creative tested
- Dynamic Creative Optimization (DCO) tested
- Ad copy: headline under 40 chars, primary text under 125 chars
- Creative refresh cadence: every 2-4 weeks for high-spend

### Account Structure (20% weight)
- Campaign Budget Optimization (CBO) vs Ad Set Budget (ABO) intentional
- Campaign consolidation: 1-3 campaigns total recommended
- Learning phase health: <30% ad sets in "Learning Limited" (FAIL >50%)
- Budget per ad set: ≥5x target CPA (minimum for learning phase exit)
- Ad set audience overlap <30% (Audience Overlap tool)
- Campaign naming conventions consistent and descriptive
- Advantage+ Sales Campaigns active for e-commerce
- Simplified campaign structure: 1-3 campaigns total (fewer, larger ad sets preferred)

### Audience & Targeting (20% weight)
- Prospecting frequency (7-day): <3.0 (WARNING 3-5, FAIL >5)
- Retargeting frequency (7-day): <8.0 (WARNING 8-12, FAIL >12)
- Custom Audiences: website visitors, customer lists, engagement
- Lookalike Audiences: multiple seed sizes tested (1%, 3%, 5%)
- Advantage+ Audience tested vs manual targeting
- Interest targeting: broad enough for algorithm optimization
- Exclusions: purchasers excluded from prospecting, overlap managed
- Location targeting reviewed for relevance

## Advantage+ Assessment

If Advantage+ features are in use:
- **Advantage+ Sales Campaigns**: catalog connected, existing customer cap set
- **Advantage+ Audience**: performance vs manual audience compared
- **Advantage+ Creative**: enhancements enabled (text, brightness, music)
- **Advantage+ Placements**: enabled (let Meta optimize placement mix)
- **Budget allocation**: Advantage+ campaigns getting fair test budget

## Special Ad Categories

If ads are in restricted categories:
- Special Ad Category declared before campaign creation
- Targeting restrictions verified (no ZIP, age 18-65+ only, no Lookalike)
- Creative compliance with category-specific policies
- Read `references/compliance.md` for full requirements

## EMQ Optimization Guide

| EMQ Score | Status | Action |
|-----------|--------|--------|
| 8.0-10.0 | Excellent | Maintain current setup |
| 6.0-7.9 | Good | Add more customer_information parameters |
| 4.0-5.9 | Fair | Implement CAPI, improve data quality |
| <4.0 | Poor | Critical: CAPI + Enhanced Matching required |

Key parameters to maximize EMQ:
- `em` (email): highest match rate signal
- `ph` (phone): second highest match signal
- `fn`, `ln` (first/last name): improves match accuracy
- `ct`, `st`, `zp` (city, state, zip): geographic matching
- `external_id`: CRM/user ID for cross-device matching

## Key Thresholds

| Metric | Pass | Warning | Fail |
|--------|------|---------|------|
| EMQ (Purchase) | ≥8.0 | 6.0-7.9 | <6.0 |
| Dedup rate | ≥90% | 70-90% | <70% |
| CTR | ≥1.0% | 0.5-1.0% | <0.5% |
| Creative formats | ≥3 | 2 | 1 |
| Creatives per ad set | ≥5 | 3-4 | <3 |
| Learning Limited | <30% | 30-50% | >50% |
| Budget per ad set | ≥5x CPA | 2-5x CPA | <2x CPA |

## Output

### Meta Ads Health Score

```
Meta Ads Health Score: XX/100 (Grade: X)

Pixel / CAPI Health: XX/100  ████████░░  (30%)
Creative:            XX/100  ██████████  (30%)
Account Structure:   XX/100  ███████░░░  (20%)
Audience:            XX/100  █████░░░░░  (20%)
```

### Deliverables
- `META-ADS-REPORT.md`: Full 50-check findings with pass/warning/fail
- EMQ improvement roadmap
- Creative fatigue alerts (any creative with CTR declining >20%)
- Quick Wins sorted by impact
- Advantage+ adoption recommendations

## Threads Placement

Threads placement GA Jan 2026, 400M+ MAU. Lower CPMs than Feed/Stories.
Currently ~0.04% of total spend. Emerging channel. Evaluate:
- Is Threads placement enabled in Advantage+ Placements?
- Monitor CPM and engagement vs other placements
- Early-mover advantage for brands with active Threads presence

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


## Arquivo: references/compliance.md

# Advertising Compliance & Privacy Reference

<!-- Updated: 2026-04-13 | v1.5 -->
<!-- Sources: Claude Research, Gemini Research -->

## Google Ads Policies

### Enforcement System: Three-Strike Policy
| Strike | Consequence | Duration |
|--------|------------|----------|
| Strike 1 | 90-day probation | Warning period |
| Strike 2 | 90-day restriction | Limited functionality |
| Strike 3 | Permanent suspension | Account terminated |

### Prohibited Content (Immediate Disapproval)
- Counterfeit goods
- Dangerous products or services
- Dishonest behavior enablement
- Inappropriate content (hate speech, violence, shocking content)

### Restricted Categories (Certification Required)
| Category | Requirement |
|----------|-------------|
| Online pharmacies | Google certification + LegitScript |
| Telemedicine | Platform certification |
| Health insurance | Certification in applicable regions |
| Gambling | State/country-specific licensing |
| Political ads | Identity verification + disclosures |
| Cryptocurrency | Certification required |
| Financial services | Clear APR/fee/terms disclosures |
| Alcohol | Age-gating + regional restrictions |
| Adult content | Age restriction + limited placements |

### Common Disapprovals
- Misleading claims (superlatives without evidence)
- Missing landing page content (404s, under construction)
- Destination mismatch (ad promise ≠ landing page)
- Prohibited content in ad text
- Trademark infringement
- Restricted healthcare claims

### Recommendations Tab: What to Accept/Reject

**Safe to accept:**
- Optimized ad rotation
- Relevant extensions
- Fix disapproved ads

**Usually reject:**
- "Raise your budget"
- "Add broad match keywords"
- "Add new keywords" (auto-suggested)
- Auto-created RSAs
- Bidding strategy switches
- Turn off Optimization Score auto-apply

---

## Meta Ads Policies

### Special Ad Categories (Restricted Targeting)
| Category | Restrictions |
|----------|-------------|
| Housing | No ZIP code, age must be 18-65+, no lookalike |
| Employment | Same restrictions as Housing |
| Credit | Same restrictions as Housing |
| **Financial Products** | **New Jan 2025**, enforced as Special Category |

All Special Ad Categories:
- Cannot target by age (18-65+ only range)
- Cannot target by ZIP code / postal code
- Cannot use Lookalike Audiences
- Must declare category before campaign creation

### Enforcement Scale
- Over 1.3 billion ads rejected or removed in 2024
- Account restrictions escalate with repeated violations
- Appeal process available but slow

### Detailed Targeting Exclusions (Removed)
- Removed from new ad sets: March 31, 2025
- Removed from boosted posts: June 10, 2025
- Existing campaigns with old exclusions stopped: January 15, 2026
- Meta cites 22.6% lower median cost per conversion without exclusions

### Content Rules
- No misleading health/weight loss claims
- Before/after images: heavily restricted
- Cryptocurrency: certification required
- Political ads: "Paid for by" disclosure required
- Personal attributes: cannot imply user has specific condition
- Sensational content: no clickbait tactics

---

## LinkedIn Ads Policies

### Restricted Industries
- Gambling and betting
- Tobacco and related products
- Weapons and ammunition
- Adult content
- Multi-level marketing
- Cryptocurrency (restricted, not prohibited)

### Professional Standards
- B2B focus expected; casual/misleading content penalized
- Thought Leader Ads must come from genuine employees
- Lead Gen Forms must have clear privacy policy
- Job postings must comply with employment laws

---

## TikTok Ads Policies

### Platform Requirements
- Content must feel native (not overly polished/corporate)
- Audio required (TikTok is sound-on)
- Must comply with music licensing for commercial use
- Creator content (Spark Ads) requires creator approval

### Restricted Categories
- Age-restricted products (alcohol, gambling): geo-gated
- Health claims: evidence required
- Financial products: risk disclosures required
- Political ads: banned in many markets

### TikTok Shop Policies
- Products must meet marketplace standards
- No counterfeit or restricted goods
- Seller verification required
- Available in 11 countries (US, UK, key Asian/European markets)

---

## Microsoft Ads Policies

### Import Considerations
- Google Ads policy approvals don't transfer
- Microsoft has separate review process
- Some Google-approved ads may be disapproved on Microsoft
- Bing audience skews older/more conservative; creative should match

### Copilot Placement Policies
- Ads in Copilot must be clearly labeled
- Copilot Checkout (Jan 2026): commerce within conversations
- Higher quality standards for conversational context

---

## Privacy Regulations (February 2026)

### Global Privacy Landscape

| Regulation | Region | Status | Key Requirement |
|-----------|--------|--------|-----------------|
| GDPR | EU/EEA | Active | Consent before tracking; data minimization |
| UK GDPR | UK | Active | Similar to EU GDPR |
| CCPA/CPRA | California | Active | Right to opt out; mandatory audits |
| 20 State Laws | US (various) | Active Jan 2026 | Indiana, Kentucky, Rhode Island newest |
| LGPD | Brazil | Active | Consent and transparency |
| PIPL | China | Active | Consent and data localization |

### Key Privacy Facts (2026)

**Privacy Sandbox is DEAD:**
- Google officially retired October 2025
- Third-party cookies remain in Chrome (~67% browser share)
- Safari and Firefox already block third-party cookies
- No separate consent prompt coming

**iOS App Tracking Transparency (ATT):**
- Average opt-in rate: ~35% (Q2 2025, up from 29% in 2022)
- Gaming highest: 37-50%
- Education lowest: 7-14%
- Apps with <30% opt-in lose 58% of ad revenue on average

**Consent Mode v2 (Mandatory for EU/EEA):**
- Enforcement tightened July 2025
- Without: 90-95% metric drops
- Advanced mode recovers 30-50% of lost conversions
- ~31% of users globally accept tracking cookies

**US State Privacy:**
- 20 state laws active by January 2026
- Texas AG: $1.4 billion settlement for tracking violations
- California CPPA: mandatory cybersecurity audits + data processing risk assessments
- Server-side tracking now architecturally necessary for compliance

### Compliance Decision Tree

```
IF serving_region INCLUDES "EU/EEA":
  → Consent Mode v2 = MANDATORY
  → Cookie consent banner = MANDATORY
  → Data Processing Agreement = MANDATORY
  → Enhanced Conversions with consent = RECOMMENDED

IF serving_region INCLUDES "California":
  → CCPA/CPRA compliance = MANDATORY
  → "Do Not Sell" link = MANDATORY
  → Data processing risk assessment = MANDATORY (2026)

IF serving_region INCLUDES any US state:
  → Check specific state law requirements
  → 20 states have active laws as of Jan 2026

FOR ALL REGIONS:
  → Server-side tracking = RECOMMENDED (bypasses most client-side issues)
  → First-party data strategy = ESSENTIAL
  → Privacy policy on landing pages = MANDATORY
```

### Healthcare-Specific Compliance

| Rule | Enforcement |
|------|-------------|
| No remarketing/retargeting for health services | Google policy: account suspension risk |
| No targeting by health conditions | Google, Meta, all platforms |
| Online pharmacy certification | Google: LegitScript required |
| Telemedicine certification | Google: platform certification |
| HIPAA considerations | US: no PHI in tracking pixels |
| Use contextual targeting | Instead of audience targeting |

### Financial Services Compliance

| Rule | Enforcement |
|------|-------------|
| Clear APR/fee/terms disclosures | Google, Meta: ad disapproval |
| Lending certification | Google: account level |
| Crypto certification | Google: account level |
| Risk disclosures | All platforms |
| Financial Products Special Category | Meta (Jan 2025): restricted targeting |
| No misleading income claims | All platforms: account suspension |

---

## 2025-2026 Changes

### Microsoft Consent Mode Deadline
- **May 5, 2025**: Consent Mode required for all campaigns targeting EEA, UK, and Switzerland
- Without implementation, conversion tracking in these regions will be severely degraded

### Meta Link Clicks Redefinition (Feb 2025)
- "Link clicks" metric now **excludes social engagement clicks** (likes, comments, shares)
- Only counts clicks that navigate away from Meta surfaces
- Affects historical benchmarking: year-over-year comparisons will show apparent drops
- Use "outbound clicks" or "landing page views" for continuity

### Meta Shops Native Checkout Phase-Out (June-August 2025)
- Native in-app checkout phased out between June and August 2025
- All checkout flows now redirect to the advertiser's website
- Update any campaigns relying on Shops checkout conversion events

### Google Call Ads Deprecation
- **February 2026**: No new call-only ad creation permitted
- **February 2027**: Existing call ads stop serving entirely
- **Migration path**: Use call assets (extensions) within Responsive Search Ads (RSAs)

### Apple Ads Rebrand (April 2025)
- "Apple Search Ads" officially renamed to **"Apple Ads"**
- Reflects expanded inventory beyond App Store search (Today tab, Search tab, product pages)
- Update all client-facing reports and documentation to use new branding

### EU Sponsored Messaging: LinkedIn (Discontinued Jan 2022)
- Message Ads and Conversation Ads **cannot be delivered to EU members** since January 2022
- LinkedIn removed EU targeting for these formats due to ePrivacy Directive
- **Never recommend Message/Conversation Ads for EU-targeting campaigns**
- Use alternative formats: Sponsored Content, Lead Gen Forms, or InMail via Sales Navigator

### Google Enhanced CPC (ECPC): Fully Deprecated (March 2025)
- ECPC bidding strategy **fully removed** as of March 2025
- Existing ECPC campaigns auto-migrated to Manual CPC (no bid adjustments)
- Recommended migration: Target CPA or Maximize Conversions with optional target

### Google Rule-Based Attribution Models (Deprecated)
- First click, linear, time decay, and position-based attribution models all removed
- All campaigns using these models were **auto-upgraded to Data-Driven Attribution (DDA)**
- DDA is now the only multi-touch attribution option in Google Ads
- Audit note: flag any client reports still referencing legacy attribution models


## Arquivo: references/meta-audit.md

# Meta Ads Audit Checklist

<!-- Updated: 2026-04-13 | v1.5 -->
<!-- Sources: Google Research PDF 1 (M01-M40), Claude Research (42-item extended), Gemini Research -->
<!-- Total Checks: 50 | Categories: 5 | See scoring-system.md for weights and algorithm -->

## Quick Reference

| Category | Weight | Check Count |
|----------|--------|-------------|
| Pixel / CAPI Health | 30% | M01-M10 (10 checks) |
| Creative (Diversity & Fatigue) | 30% | M25-M32 (8 checks) + M-CR1 through M-CR4 (4 extended) |
| Account Structure | 20% | M11-M18 + M33-M40 (16 checks) + M-ST1, M-ST2 (2 extended) |
| Audience & Targeting | 20% | M19-M24 (6 checks) |

---

## Pixel / CAPI Health (30% weight)

| ID | Check | Severity | Pass | Warning | Fail |
|----|-------|----------|------|---------|------|
| M01 | Meta Pixel installed | Critical | Pixel firing on all pages | Firing on most pages (>90%) | Pixel not firing |
| M02 | Conversions API (CAPI) active | Critical | Server-side events sending alongside pixel. Note: Offline Conversions API permanently discontinued May 2025. All offline tracking now uses CAPI with action_source="physical_store". Flag any accounts still configured for Offline Conversions API as FAIL | CAPI planned but not deployed | No CAPI (30-40% data loss post-iOS 14.5) OR still configured for discontinued Offline Conversions API |
| M03 | Event deduplication | Critical | event_id matching between pixel and CAPI events; ≥90% dedup rate | event_id present but <90% dedup rate | Missing event_id (double-counting) |
| M04 | Event Match Quality (EMQ) | Critical | Tiered EMQ targets: Purchase ≥8.5, AddToCart ≥6.5, PageView ≥5.5. Case study: EMQ 8.6→9.3 = CPA -18%, match rate +24%, ROAS +22% | EMQ 6.0-7.9 (Purchase) | EMQ <6.0 (Purchase) |
| M05 | Domain verification | High | Business domain verified in Business Manager | N/A | Domain not verified |
| M06 | Aggregated Event Measurement (AEM) | High | Top 8 events configured and prioritized correctly | Events configured but not prioritized | AEM not configured |
| M07 | Standard events vs custom | High | Using standard events (Purchase, AddToCart, Lead, etc.) | Mix of standard and custom | Custom events replacing standard events |
| M08 | CAPI Gateway | Medium | CAPI Gateway deployed for simplified server-side | Direct CAPI integration active | N/A |
| M09 | iOS attribution window | High | 7-day click / 1-day view configured | 1-day click only | Attribution not configured |
| M10 | Data freshness | Medium | Events firing in real-time (no >1hr lag in Events Manager) | <4hr lag | >4hr lag or intermittent firing |

---

## Creative: Diversity & Fatigue (30% weight)

| ID | Check | Severity | Pass | Warning | Fail |
|----|-------|----------|------|---------|------|
| M25 | Creative format diversity | Critical | ≥3 formats active (static image, video, carousel) | 2 formats | Only 1 format used |
| M26 | Creative volume per ad set | High | ≥10 creatives for Advantage+ Sales campaigns, ≥5 for standard. Research: 25 diverse creatives = 17% more conversions at 16% lower cost | 3-4 creatives | <3 creatives per ad set |
| M27 | Video aspect ratios | High | 9:16 vertical video present for Reels/Stories | Only 1:1 or 4:5 video | No video assets |
| M28 | Creative fatigue detection | Critical | No creatives with CTR drop >20% over 14 days while active. Andromeda compressed lifespan to 2-4 weeks (was 6-8). Creative Similarity Score: ads >60% similar get retrieval suppression by Andromeda | CTR drop 10-20% | CTR drop >20% + frequency >3 (fatigue confirmed) |
| M29 | Hook rate (video) | High | Video ads: <50% skip rate in first 3 seconds | 50-70% skip rate | >70% skip rate in first 3s |
| M30 | Social proof utilization | Medium | Top organic posts boosted as partnership/Spark ads | Some organic boosting | No organic content leveraged |
| M31 | UGC / social-native content | High | ≥30% of creative assets are UGC or social-native | 10-30% UGC content | <10% UGC (all polished/corporate) |
| M32 | Advantage+ Creative | Medium | Advantage+ enhancements enabled (test vs control) | N/A | Not tested |
| M-CR1 | Creative freshness | High | New creative tested within last 14-21 days (tightened from 30d due to Andromeda acceleration) | New creative 21-45 days ago | No new creative in >45 days |
| M-CR2 | Frequency: Prospecting (ad set) | High | Ad set frequency <3.0 in last 7 days | Frequency 3.0-5.0 | Frequency >5.0 (audience exhausted) |
| M-CR3 | Frequency: Retargeting | Medium | Ad set frequency <8.0 in last 7 days | Frequency 8.0-12.0 | Frequency >12.0 |
| M-CR4 | CTR benchmark | High | CTR ≥1.0% | CTR 0.5-1.0% | CTR <0.5% |

---

## Account Structure (20% weight)

| ID | Check | Severity | Pass | Warning | Fail |
|----|-------|----------|------|---------|------|
| M11 | Campaign count | High | 1-3 campaigns total recommended. Jon Loomer: "One campaign per goal. Rarely need multiple ad sets for targeting" | 4-5 campaigns | >5 campaigns (over-fragmented) |
| M12 | CBO vs ABO appropriateness | High | CBO for >$500/day; ABO for testing <$100/day | Mismatched but functional | CBO on <$100/day OR ABO on >$500/day |
| M13 | Learning phase status | Critical | <30% of ad sets in "Learning Limited" | 30-50% Learning Limited | >50% ad sets "Learning Limited" |
| M14 | Learning phase resets | High | No unnecessary edits during learning phase | 1-2 minor resets | Frequent resets from edits during learning |
| M15 | Advantage+ Sales campaign | Medium | Advantage+ Sales (renamed from ASC early 2025) active for e-commerce with catalog. Existing customer budget cap eliminated Feb 2025. Research: 22% higher ROAS, 11.7% CPA improvement | Advantage+ Sales tested but paused | Not tested despite eligible catalog |
| M16 | Ad set consolidation | High | No overlapping ad sets targeting same audience | Minor overlap (<20%) | Significant audience overlap (>30%) |
| M17 | Budget distribution | High | All ad sets getting ≥$10/day | Some ad sets $5-$10/day | Ad sets getting <$5/day |
| M18 | Campaign objective alignment | High | Objective matches actual business goal | N/A | Objective mismatched (e.g., Traffic for Sales) |
| M33 | Advantage+ Placements | Medium | Advantage+ Placements enabled (unless exclusion needed) | Manual placements (justified) | Manual placements limiting delivery without reason |
| M34 | Placement performance review | Medium | Breakdown reviewed monthly; underperformers excluded | Reviewed quarterly | Never reviewed |
| M35 | Attribution setting | High | Attribution windows verified post-Jan 2026 changes (7-day and 28-day view-through windows REMOVED January 2026). 7-day click / 1-day view configured where available | 1-day click only | Attribution not configured or still expecting removed view-through windows |
| M36 | Bid strategy appropriateness | High | Cost Cap for margin protection; Lowest Cost for volume | N/A | Bid Cap set below historical CPA |
| M37 | Frequency cap monitoring (campaign) | High | Campaign-level prospecting frequency <4.0 (7-day) | Frequency 4.0-6.0 | Frequency >6.0 |
| M38 | Breakdown reporting | Medium | Age, gender, placement, platform reviewed monthly | Reviewed quarterly | Never reviewed |
| M39 | UTM parameters | Medium | UTM parameters on all ad URLs for GA4 attribution | UTMs on some ads | No UTM parameters |
| M40 | A/B testing active | Medium | At least 1 active A/B test (Experiments) | Test planned | No testing infrastructure |
| M-ST1 | Budget adequacy | High | Daily budget ≥5× target CPA per ad set | Budget 2-5× CPA | Budget <2× target CPA |
| M-ST2 | Budget utilization | Medium | >80% of daily budget being utilized | 60-80% utilization | <60% utilization |

---

## Audience & Targeting (20% weight)

| ID | Check | Severity | Pass | Warning | Fail |
|----|-------|----------|------|---------|------|
| M19 | Audience overlap | High | <20% overlap between active ad sets | 20-40% overlap | >40% overlap between ad sets |
| M20 | Custom Audience freshness | High | Website Custom Audiences refreshed within 180 days | 180-365 days old | >365 days old or not created |
| M21 | Lookalike source quality | Medium | Lookalike source ≥1,000 users from high-value events | 500-1,000 users | <500 users or low-value source |
| M22 | Advantage+ Audience testing | Medium | Advantage+ Audience tested vs manual | N/A | Not tested |
| M23 | Exclusion audiences | High | Purchasers/converters excluded from prospecting | Partial exclusions | No purchaser exclusions from prospecting |
| M24 | First-party data utilization | High | Customer list uploaded for Custom Audience + Lookalike | List uploaded but not refreshed | No first-party data uploaded |

---

## Andromeda & Platform Changes (v1.5)

| ID | Check | Severity | Pass | Warning | Fail |
|----|-------|----------|------|---------|------|
| M-AN1 | Andromeda creative diversity | Critical | Ads genuinely diverse across creative concepts, messaging motivators, visual styles. Creative Similarity Score <60% across ad set. Different motivators unlock new audiences 89% of the time | Some diversity but similar visual templates or minor copy variations | All ads are minor variations (Andromeda clusters similar ads with Entity IDs; 100 minor variations = no better than 10) |
| M-AT1 | Attribution window post-Jan 2026 | High | Attribution windows verified and aligned with business model after Jan 2026 removal of 7-day/28-day view-through options | Using default settings without review | Attribution settings not configured or still expecting removed windows |
| M-IA1 | Incremental Attribution testing | Medium | Meta Incremental Attribution (launched April 2025) evaluated or active for measuring real causal impact via AI-powered holdout testing | N/A | Not evaluated despite sufficient budget (>$5K/month) |
| M-TH1 | Threads placement evaluation | Low | Threads placement reviewed (GA Jan 2026, 400M+ MAU). Lower CPMs but only ~0.04% of ad spend in Q3 2025. Worth testing for incremental reach | N/A | Not evaluated |

---

## Context Notes

- **Detailed targeting exclusions removal (2025-2026)**: Meta phased out detailed targeting exclusions starting March 2025, with full removal by January 2026. Advertisers must now use Custom Audience exclusions or Advantage+ Audience instead.
- **Flexible Ads (2024)**: Format launched mid-2024 that automatically optimizes creative elements (headline, image, video) per placement. Evaluate adoption alongside Advantage+ Creative enhancements.
- **Financial Products Special Ad Category (Jan 2025)**: Financial products (loans, insurance, credit cards, investment services) are now enforced as a Special Ad Category with the same targeting restrictions as Housing/Employment/Credit.
- **Andromeda (Oct 2025)**: Meta's AI retrieval engine filters tens of millions of ads down to ~1,000 candidates using 10,000x more complex models. Creative diversity is now the #1 performance lever.
- **Offline Conversions API (May 2025)**: Permanently discontinued. Use CAPI with action_source="physical_store" for offline tracking.
- **Link clicks redefinition (Feb 2025)**: Meta redefined "link clicks" to exclude social engagement clicks. Accounts comparing pre/post Feb 2025 data may see apparent CTR drops. This is a metric change, not a performance decline.
- **Meta Shops checkout (June-August 2025)**: Native checkout phased out, redirects to website.
- **Advantage+ Sales**: Renamed from ASC early 2025. Customer budget cap eliminated Feb 2025.

---

## Quick Wins (Meta)

| Check | Fix | Time |
|-------|-----|------|
| M02: CAPI setup | Deploy via CAPI Gateway (simplified) or direct integration | 15 min (Gateway) |
| M05: Domain verification | Verify domain in Business Manager | 5 min |
| M09: Attribution window | Set to 7-day click / 1-day view in ad set settings | 2 min |
| M23: Exclusion audiences | Create Custom Audience of purchasers, exclude from prospecting | 10 min |
| M25: Format diversity | Add video or carousel to single-image-only ad sets | 15 min |
| M39: UTM parameters | Add UTM template at campaign level | 5 min |
| M35: Attribution setting | Switch from 1-day click to 7-day click / 1-day view | 2 min |

---

## Special Ad Categories Compliance

If running ads in restricted categories, these ADDITIONAL checks apply:

| Category | Requirement | Enforcement |
|----------|-------------|-------------|
| Housing | No ZIP code targeting, age 18-65+ only, no Lookalike | Campaign disapproval |
| Employment | Same as Housing | Campaign disapproval |
| Credit | Same as Housing | Campaign disapproval |
| Financial Products | New Jan 2025: enforced as Special Category | Campaign disapproval |

Must declare Special Ad Category BEFORE campaign creation. See `compliance.md` for full details.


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
