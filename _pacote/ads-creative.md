---
name: ads-creative
description: "Cross-platform creative quality audit covering ad copy, video, image, and format diversity across all platforms. Detects creative fatigue, evaluates platform-native compliance, and provides production priorities. Use when user says creative audit, ad creative, creative fatigue, ad copy, ad design, or creative review."
user-invokable: false
---

<!-- Updated: 2026-04-13 | v1.5 -->

# Cross-Platform Creative Quality Audit

## Process

1. Collect creative assets or performance data from active platforms
2. Read `references/platform-specs.md` for creative specifications
3. Read `references/benchmarks.md` for CTR/engagement benchmarks
4. Read `references/scoring-system.md` for weighted scoring algorithm
5. **Validate**: confirm at least one platform has creative data (assets or performance metrics) before proceeding
6. Evaluate creative quality per platform
7. Assess cross-platform creative consistency
8. **Validate**: verify fatigue signals reference actual performance trends, not assumptions
9. Generate production priority recommendations

## Per-Platform Assessment

### Google Ads Creative
- RSA: ≥8 unique headlines, ≥3 descriptions per ad group
- RSA ad strength: "Good" or "Excellent"
- Pin usage: minimal and strategic (over-pinning kills RSA flexibility)
- Extensions: sitelinks (≥4), callouts (≥4), structured snippets, image
- PMax asset groups: text + image + video + optional product feed
- YouTube: video quality, hook, subtitles (see ads-youtube sub-skill)

### Meta Ads Creative
- Format diversity: ≥3 formats active (image, video, carousel, collection)
- Creative volume: ≥5 creatives per ad set
- Fatigue detection: CTR declining >20% over 14 days = FAIL
- Video length: 15s max Stories/Reels, 30s max Feed
- UGC/testimonial content tested
- Advantage+ Creative enhancements enabled
- Headline under 40 chars, primary text under 125 chars

### LinkedIn Creative
- Thought Leader Ads active, ≥30% budget for B2B
- Format diversity: ≥2 formats tested (single image, carousel, video, document)
- Video ads tested
- Creative refresh: every 4-6 weeks
- Professional tone appropriate for platform

### TikTok Creative
- ≥6 creatives per ad group (Critical requirement)
- All video 9:16 vertical 1080x1920 (non-negotiable)
- Native-looking content (not corporate)
- Hook in first 1-2 seconds
- No creative active >7 days with declining CTR
- Spark Ads tested (~3% CTR vs ~2% standard)
- Sound-on optimization (never silent)
- Safe zone compliance: X:40-940, Y:150-1470
- Trending audio used

### Microsoft Creative
- RSA: ≥8 headlines, ≥3 descriptions
- Multimedia Ads tested (unique rich format)
- Ad copy optimized for Bing demographics (older, higher income, professional)
- Action Extension utilized (unique to Microsoft)
- Filter Link Extension tested

## Creative Fatigue Detection

### Signals of Fatigue
| Signal | Threshold | Action |
|--------|-----------|--------|
| CTR declining | >20% over 14 days | Refresh creative |
| Frequency (Meta) | >5.0 prospecting, >12.0 retargeting | New audience or creative |
| Watch time declining (TikTok) | <3s average | New hook needed |
| QS declining (Google) | Drop of 2+ points | Refresh ad copy |
| Engagement rate drop | >30% decline | Full creative overhaul |

### Refresh Cadence by Platform
| Platform | Recommended Refresh |
|----------|-------------------|
| TikTok | Every 7-10 days (fastest fatigue) |
| Meta | Every 14-21 days |
| LinkedIn | Every 4-6 weeks |
| Google Search | Every 8-12 weeks |
| Microsoft | Every 8-12 weeks |
| YouTube | Every 4-8 weeks |

## Format Diversity Matrix

Evaluate which formats are active per platform:

| Format | Google | Meta | LinkedIn | TikTok | Microsoft |
|--------|--------|------|----------|--------|-----------|
| Static Image | RSA image ext | ✅ | ✅ | ❌ | Multimedia |
| Video | YouTube, PMax | ✅ | ✅ | ✅ (required) | ✅ (9:16 vertical, April 2025) |
| Carousel | ❌ | ✅ | ✅ | ❌ | ❌ |
| Collection | ❌ | ✅ | ❌ | ❌ | ❌ |
| Document | ❌ | ❌ | ✅ | ❌ | ❌ |
| Shopping | PMax, Shopping | Catalog | ❌ | Shop | Shopping |

**Apple Ads Format Support:**

| Format | Apple Ads |
|--------|-----------|
| Static Image | ✅ (Custom Product Pages) |
| Video | ✅ (App preview videos) |
| Search Tab | ✅ (banner) |
| Today Tab | ✅ (editorial-style) |

## Andromeda Creative Similarity Score (Meta)

Meta's Andromeda engine (launched October 2025) clusters ads with >60% similarity and suppresses delivery
of near-identical creatives. 100 minor variations (color swaps, small text changes)
perform no better than 10 genuinely distinct creatives. Evaluate:
- Are creatives genuinely diverse in concept, angle, and format?
- Flag accounts relying on iterative variations rather than distinct concepts
- Recommend testing fundamentally different hooks, formats, and value propositions

## Symphony Automation Awareness (TikTok, 2025)

TikTok's Symphony AI (2025) generates creative variations from product URLs. Assess:
- Whether account uses AI-generated vs original creatives
- Quality and performance comparison of Symphony vs manual creatives
- Impact on creative refresh strategy (Symphony can accelerate iteration)

## Creative Health Scoring Weights

```
Format Diversity:      25%  ████████░░
Fatigue Signals:       25%  ████████░░
Platform Compliance:   20%  ██████░░░░
Refresh Cadence:       15%  █████░░░░░
Volume:                15%  █████░░░░░
```

Grade: A (90-100), B (75-89), C (60-74), D (40-59), F (<40).

## Creative Check IDs

| ID | Check | Severity |
|----|-------|----------|
| CR-01 | Format diversity: >=3 formats per platform | High |
| CR-02 | Creative volume: meets platform minimums | High |
| CR-03 | Fatigue detection: CTR/engagement declining past thresholds | Critical |
| CR-04 | Refresh cadence: within platform-recommended cycle | High |
| CR-05 | Platform compliance: specs, safe zones, text limits | Critical |
| CR-06 | Hook quality: first 1-5s engagement (video) or headline impact (static) | High |
| CR-07 | UGC ratio: UGC/testimonial content tested on Meta and TikTok | Medium |
| CR-08 | Video specs: codec, resolution, aspect ratio per platform | Medium |
| CR-09 | Safe zone compliance: critical elements within 900x1000px usable area | Medium |
| CR-10 | Andromeda diversity: genuinely distinct concepts, not iterative variations (Meta) | High |

## Universal Creative Best Practices

### Cross-Platform Safe Zone
- 900x1000px usable area works across all vertical placements
- Keep critical elements centered and within safe margins
- Test on mobile devices (75%+ of ad impressions are mobile)

### Ad Copy Principles
- Lead with benefit, not feature
- Include clear CTA (what should they do next?)
- Match ad message to landing page (message match)
- Use numbers and specifics over vague claims
- Test emotional vs rational appeals

### Video Production Standards
- H.264 codec, AAC audio, MP4 container
- Minimum 720p (1080p preferred)
- Subtitles/captions always (accessibility + sound-off viewing)
- Brand mention within first 5s (awareness) or at CTA (performance)

## Output

### Creative Quality Report

```
Cross-Platform Creative Health

Google:     ████████░░  X/X checks passing
Meta:       ██████████  X/X checks passing
LinkedIn:   ███████░░░  X/X checks passing
TikTok:     █████░░░░░  X/X checks passing
Microsoft:  ████████░░  X/X checks passing
```

### Deliverables
- `CREATIVE-AUDIT-REPORT.md`: Per-platform creative assessment
- Fatigue alerts (any creative past refresh cadence)
- Format diversity gaps per platform
- Production priority list (most impactful creative to produce next)
- Quick Wins (format conversions, CTA changes, Spark Ads setup)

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


## Arquivo: references/platform-specs.md

# Platform Creative Specifications

<!-- Updated: 2026-04-13 | v1.5 -->
<!-- Sources: Google Research PDF 3, Claude Research, 2026 Platform Research -->

## Google Ads

### Responsive Search Ads (RSA)
| Component | Min | Max | Char Limit |
|-----------|-----|-----|------------|
| Headlines | 3 | 15 | 30 chars each |
| Descriptions | 2 | 4 | 90 chars each |
| Display Paths | N/A | 2 | 15 chars each |
| Final URL | 1 | 1 | Required |

Best practice: 8-10 headlines, 2-3 descriptions (Claude), 12-15 for Excellent (Google).

**Pinning Rules:**
- Pin 1 headline to Position 1 (brand/main keyword)
- Pin 1 headline to Position 2 (secondary angle)
- Each pinned position: provide 2-3 variants
- Leave Position 3 unpinned
- Never pin all positions (kills Ad Strength)

**Dynamic Insertion:**
```
{KeyWord:Default Text}              # Keyword insertion
{COUNTDOWN(YYYY/MM/DD HH:MM:SS)}   # Countdown timer
{LOCATION(City)}                    # Location insertion
{CUSTOMIZER.attribute:default}      # Ad customizer
```

### Performance Max Asset Groups
| Asset Type | Spec | Max Per Group |
|-----------|------|---------------|
| Marketing Image | 1200×628 (1.91:1) | 20 total |
| Square Image | 1200×1200 (1:1) | (in 20) |
| Portrait Image | 960×1200 (4:5) | (in 20) |
| Logo (landscape) | 1200×300 (4:1) | 5 total |
| Logo (square) | 1200×1200 (1:1) | (in 5) |
| Video (landscape) | 1920×1080 (16:9) | 5 total |
| Video (square) | 1080×1080 (1:1) | (in 5) |
| Video (vertical) | 1080×1920 (9:16) | 5 vertical |
| Headlines | 30 chars | 5 |
| Long Headlines | 90 chars | 5 |
| Descriptions | 90 chars | 5 |
| Short Description | 60 chars | 1 |
| Business Name | 25 chars | 1 |

**Image:** Min 128×128, max 5120×5120, max 5MB, JPG/PNG
**Video:** Min 10s, rec 60s, min 480p, rec 1080p+, MP4/MOV, max 256MB

### YouTube Ad Formats
| Format | Ratio | Resolution | Duration | Skip |
|--------|-------|-----------|----------|------|
| Skippable In-Stream | 16:9 | 1920×1080 | 12s-3min (rec 15-30s) | After 5s |
| Non-Skippable | 16:9 | 1920×1080 | 15-60s (expanded 2025) | No |
| Bumper | 16:9 | 1920×1080 | ≤6s | No |
| In-Feed | 16:9 | 1920×1080 | Any | N/A |
| YouTube Shorts | 9:16 | 1080×1920 | ≤60s | Swipe |

**YouTube Shorts Safe Zone:** Center 1080×1420px. Bottom 480px = UI overlay.
**Shorts CTA timing:** CTA button appears at **3 seconds** for PMax/App/Demand Gen campaigns, **10 seconds** for Video View/Reach campaigns. Music/voiceover increases conversions by 20%+.

### Google Extensions / Assets
| Type | Char Limit | Max Count | Notes |
|------|-----------|-----------|-------|
| Sitelink | 25 text, 35 desc ×2 | 20 | Min 4 rec; +3.5% conv with 6 |
| Callout | 25 chars | 20 | Min 4 rec |
| Structured Snippet | 25 chars | 2 sets | Predefined headers |
| Image | 1:1 or 1.91:1 | 20 | Min 1MB |
| Call | Phone number | 1 | With call tracking |
| Lead Form | 30 headline, 200 desc | 1 | Privacy URL required |
| Price | 25 header, 25 desc | 8 items | Min 3 |
| Promotion | 20 item | 1 | Schedulable |

### Ad Strength Scoring
- Headline uniqueness (Levenshtein distance)
- Keyword inclusion in headlines
- 3-7 headlines = Poor/Average, 8-10 = Good, 11-15 = Excellent
- "Excellent" → ~12-15% more conversions (diagnostic, not direct factor)

---

## Meta Ads

### Image Specs
| Placement | Ratio | Size | Max |
|-----------|-------|------|-----|
| Feed (preferred) | 4:5 | 1080×1350 | 30MB |
| Feed (supported) | 1:1 | 1080×1080 | 30MB |
| Stories/Reels | 9:16 | 1080×1920 | 30MB |
| Right Column | 1:1 | 1080×1080 | 30MB |
| Min width: 600px (1080px rec). No hard 20% text rule but AI penalizes heavy text.

### Video Specs
| Placement | Ratio | Resolution | Max Duration | Max Size |
|-----------|-------|-----------|-------------|----------|
| Feed | 4:5 (pref) | 1080×1350 | 241 min | 4GB |
| Feed | 1:1 | 1080×1080 | 241 min | 4GB |
| Stories | 9:16 | 1080×1920 | 120s | 4GB |
| Reels | 9:16 | 1080×1920 | 90s (rec 15-30s) | 4GB |
| In-Stream | 16:9 | 1920×1080 | 15 min | 4GB |

**Reels Safe Zone:** Center 1080×1300px. Bottom 35% (~670px) = CTA, caption, reactions.

### Text Limits
| Component | Recommended | Max |
|-----------|------------|-----|
| Primary Text | 125 chars | 2200 |
| Headline | 27-40 chars | N/A |
| Description | 20 chars (carousel) | N/A |
| Reels Primary | 72 chars | N/A |

### Carousel
- 2-10 cards, all 1:1 (1080×1080)
- Per card: Headline 40 chars, Description 20 chars
- Unique URL per card supported

### Advantage+ Creative Enhancements
Auto-adjustments when enabled: brightness/contrast, art filters, aspect ratio crops, music addition, text variations, video from static images. Test via A/B split.

### Quality Rankings
Three signals: Quality Ranking, Engagement Rate Ranking, Conversion Rate Ranking.
Rated: Above Average / Average / Below Average (10th, 35th, 55th percentile).

---

## TikTok Ads

### Video Specs
| Type | Min Resolution | Duration | Max Size | Min Bitrate |
|------|---------------|----------|----------|-------------|
| In-Feed (Non-Spark) | 540×960 (9:16) | 5-60s | 500MB | 516kbps |
| Spark Ads | Organic specs | Organic | N/A | N/A |
| TopView | 720×1280 (9:16) | 5-60s | 500MB | 2500kbps |
| Brand Takeover | 720×1280 | 3-5s | 2MB img / 500MB vid | N/A |

Recommended: 1080×1920, MP4/MOV, H.264, audio required, captions required.

### TikTok Safe Zone
```
Top:    0-150px   → Status bar, account info
Right:  0-140px   → Like, comment, share, profile
Bottom: 0-450px   → Caption, music, CTA, nav bar

SAFE BOX: X:40-940px, Y:150-1470px (900×1320px)
```
All critical text, logos, CTAs MUST be within safe box.
**Video Shopping Ads (VSA):** Increase bottom clearance to **450px** for product card overlay. Safe box becomes X:40-940px, Y:150-1320px.

### Smart+ Specs
- Up to 30 ad groups per campaign
- Up to 50 creatives per asset group
- Symphony AI auto-generates variations

---

## LinkedIn Ads

### Single Image
| Component | Spec |
|-----------|------|
| Image (landscape) | 1200×627 (1.91:1) |
| Image (square) | 1080×1080 (1:1): better engagement |
| Max file | 5MB, PNG/JPG |
| Intro text | 150 chars rec / 600 max |
| Headline | 70 chars rec / 200 max |
| Description | 100 chars (desktop only) |
| CTA Button | Predefined list |

### Video
| Component | Spec |
|-----------|------|
| Format | MP4 required |
| Size | 75KB - 500MB |
| Duration | 3s - 30min (rec 15-30s) |
| Resolution | 360p min (720p+ rec) |
| Aspect Ratios | 16:9 (landscape), 1:1 (square), 9:16 (mobile only) |

### Document Ads
- PDF, DOC, DOCX, PPT, PPTX
- 100MB max, 300 pages max (10-20 rec)

### Messaging
| Type | Component | Limit |
|------|-----------|-------|
| Message Ad | Subject | 60 chars |
| Message Ad | Body | 1,500 chars |
| Message Ad | CTA | 20 chars |
| Conversation Ad | Intro | 500 chars |
| Conversation Ad | CTA buttons | 5 max, 25 chars each |

### Audience Requirements
- Minimum: 500 members for delivery
- Recommended: 50,000-300,000
- Predictive Audiences seed: 300+ members
- Company list upload: up to 300,000

---

## Microsoft Ads

### RSA (mirrors Google)
| Component | Limit |
|-----------|-------|
| Headlines | 3-15, 30 chars each |
| Descriptions | 2-4, 90 chars each |
| Display Paths | 2, 15 chars each |

### Multimedia Ads (unique)
| Component | Spec |
|-----------|------|
| Image | 1200×628 (1.91:1) |
| Short Headline | 30 chars |
| Long Headline | 90 chars |
| Description | 90 chars |
| Business Name | 25 chars |

### Video Ads (v1.5, April 2025+)
| Format | Ratio | Resolution | Duration | Notes |
|--------|-------|-----------|----------|-------|
| Vertical Video | 9:16 | 1080×1920 | Up to 90s | Added April 2025 |
| Horizontal Video | 16:9 | 1920×1080 | Up to 90s | Standard |
| Square Video | 1:1 | 1080×1080 | Up to 90s | Audience Network |
| CTV Non-Skippable | 16:9 | 1920×1080 | 30s | Netflix, Max, Hulu, Roku, discovery+ |

**Copilot Image Animation (Nov 2025 pilot):** Converts static images to video assets automatically.

### Microsoft-Unique Extensions
| Extension | Description |
|-----------|-------------|
| Action Extension | Predefined action buttons |
| Filter Link Extension | Category-based deep links |
| Review Extension | Third-party review quotes |

---

## Cross-Platform Standards

### Universal Safe Zone (Vertical Video)
For content running across TikTok + Reels + Shorts + Stories:
```
Safe intersection: 900×1000px center
X: 40-940px (900px wide)
Y: 450-1450px (1000px tall)
```

### Character Normalization
| Component | Safe Limit | Strictest Platform |
|-----------|-----------|-------------------|
| Short headline | 30 chars | Google/Microsoft RSA |
| Long headline | 70 chars | LinkedIn recommended |
| Primary description | 90 chars | Google/Microsoft RSA |
| Short description | 25 chars | Extension callouts |

### Video Encoding Standard
| Component | Recommended |
|-----------|-------------|
| Video codec | H.264 High Profile |
| Audio codec | AAC |
| Audio level | -14 LUFS |
| Container | MP4 |
| Frame rate | 30fps |
| Color space | Rec. 709 |
| Bitrate (1080p) | 8-12 Mbps |

### Aspect Ratio Master Chart
| Ratio | Dimensions | Used By |
|-------|-----------|---------|
| 16:9 | 1920×1080 | YouTube, Google Display, LinkedIn Landscape |
| 9:16 | 1080×1920 | TikTok, Reels, Shorts, Stories |
| 4:5 | 1080×1350 | Meta Feed (preferred) |
| 1:1 | 1080×1080 | Meta Feed, LinkedIn, Carousel |
| 1.91:1 | 1200×628 | Google PMax, LinkedIn Single Image |
| 4:1 | 1200×300 | Google Logo (landscape) |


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
