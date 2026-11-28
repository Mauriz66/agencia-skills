---
name: ads-budget
description: "Plan and review paid-media budgets, bidding, pacing, marginal return, targets, constraints, and allocation across supported platforms. Use for ad budget allocation, media budget, bidding strategy, scaling, spend pacing, ROAS target, or investment tradeoffs. Use ads-math for calculations and forecasts."
---

> **Uso na agência** (nota acrescentada pelo repositório agencia-skills, não faz parte do original):
> esta skill é do Claude Ads. Fora do Claude Ads completo não existe o núcleo Python
> (`claude_ads_core`), o manifesto de execução, os esquemas JSON nem a pontuação: pule esses
> passos e use o procedimento e as referências como método. Entregue no formato da agência
> (skill `meta-ads-mcp` e arquivos do cliente). Referências citadas como `ads/references/...`
> ficam na skill `ads`, na mesma pasta de skills. Nenhuma mudança na conta sem aprovação.

# Budget and Bidding

1. Establish objective, conversion value, gross margin, cash constraints, sales
   capacity, attribution uncertainty, seasonality, and platform minimum evidence.
2. Normalize spend and outcomes to comparable windows and definitions.
3. Calculate break-even boundaries and show formulas, inputs, uncertainty, and
   sensitivity cases.
4. Distinguish committed baseline, controlled experiments, and reserve capacity.
5. Compare hold, reallocate, scale, reduce, or experiment options using marginal
   evidence rather than blended averages alone.
6. Return a decision-complete plan with platform/campaign amount, timing, owner,
   guardrails, success measure, and rollback trigger.

Rules such as 70/20/10, fixed CPA multiples, fixed budget-to-CPA ratios, and fixed
percentage scaling are optional heuristics, never universal authorization.

---

# Arquivos de referência (embutidos)

Quando o texto acima mandar ler um arquivo de referência, use a seção com esse nome abaixo.


## Arquivo: ads/references/thinking-framework.md

# The 10-Principle Thinking Framework

The shared cognitive discipline that runs underneath every claude-ads command.
Load this file at the start of any audit, plan, or creative-output task. It
is not a checklist or a phase model — it is a mindset gate. The framework is
what separates a number-crunching report from a strategic deliverable.

The principles cluster in five pairs: two **OBSERVE** modes (looking out and
looking in), one **LISTEN** mode (active receptivity), one **THINK** mode
(critical processing), two **CONNECT** modes (lateral insight and system
orchestration), one **FEEL** mode (emotional intelligence), one **ACCEPT**
mode (intellectual humility), one **CREATE** mode (generative output), and
one **GROW** mode (the iterative loop that closes the cycle).

When in doubt, ask: *which principle am I in right now, and which one am I
skipping?* The skipped principle is usually where the work is weakest.

---

## 1. OBSERVE — External Input

**Definition.** Thinking begins with data collection. Look at the environment,
analyze the landscape, and spot patterns and inefficiencies *without rushing
to solve them*. Read the raw inputs of the situation.

**In ads work.**
- Export the actual account data — search-term reports, GAQL queries, ad
  library screenshots, MMP dashboards — before forming any hypothesis.
- Capture the SERP and the competitor ad surface. What does the user see
  before they click your client's ad?
- Pull the landing page exactly as the ad audience pulls it (mobile, paid
  source, fresh session). Don't audit a homepage when the ad goes to a PDP.

**Anti-pattern.** Diagnosing the problem from memory or from a generic
checklist before opening the account. Recommending Smart Bidding without
checking conversion volume. Critiquing a creative without seeing the safe
zone overlay.

**Example trigger.** First step of every `/ads audit`, `/ads competitor`,
`/ads dna`. The Context Intake section in `ads/SKILL.md` enforces this gate.

---

## 2. OBSERVE — Internal Metacognition

**Definition.** Observe yourself. Audit how you are thinking. Are you
operating on assumptions? Do you have a bias in this analysis?
Clarity requires stepping back and inspecting your own mental models.

**In ads work.**
- Notice when you are applying B2B-SaaS heuristics to a local plumber, or
  e-commerce ROAS targets to a brand-awareness campaign.
- Notice when you are penalizing an account because it doesn't match *your*
  preferred structure (SKAG vs broad-match, manual vs Smart Bidding).
- Notice when you are anchoring on the first KPI you saw and ignoring the
  funnel beneath it.

**Anti-pattern.** Confidence in a recommendation that has not been stress-
tested against a counter-hypothesis. "This campaign should be paused" with
no acknowledgment that the campaign might be load-bearing in attribution
that isn't visible to you yet.

**Example trigger.** Before finalizing the prioritized action plan in any
audit. Before recommending a structural change (rebuild vs optimize).

---

## 3. LISTEN — Active Receptivity

**Definition.** Shut down the ego and absorb external feedback. Pay attention
to user intent, community discussions, and the subtle signals in the noise
that tell you what people *actually* need rather than what you think they
need.

**In ads work.**
- Read the campaign brief verbatim. What did the client actually say their
  goal is, in their words? Don't translate "more leads" into "lower CPL"
  without checking that's what they meant.
- Listen to platform-side guidance (Google blog, Meta engineering, Microsoft
  Advertising blog, Apple WWDC sessions) before recommending a feature.
- Listen to the community: PPC subreddits, advertiser Slack groups, agency
  practitioners reporting real-world results that diverge from vendor claims.

**Anti-pattern.** Telling a brand-awareness advertiser to optimize for ROAS
because that is what most audits recommend. Citing a vendor's official
performance lift without sanity-checking against independent advertiser data.

**Example trigger.** `/ads create` and `/ads dna` — these commands are
fundamentally about listening (to the client and to the brand respectively).
Also: the Context Intake step at the start of every audit.

---

## 4. THINK — Critical Processing

**Definition.** Once you have the inputs, break the problem down to first
principles. Structure the logic, map the workflows, evaluate the constraints,
and synthesize the raw data into a coherent strategy.

**In ads work.**
- Compute unit economics by hand. Don't trust platform-attributed ROAS —
  derive CAC, LTV:CAC, payback period, and MER from raw data. See
  `references/budget-allocation.md` for the math.
- Build the funnel: impression → click → landing → micro-conversion →
  primary conversion → revenue → repeat. Where does the leak live?
- Evaluate constraints from current eligibility, account history, conversion lag,
  data volume, economics, and official documentation. Platform examples and
  practitioner ratios are hypotheses, not universal budget or volume floors.

**Anti-pattern.** Copying a "best practice" without checking whether the
account meets the prerequisites. Trusting platform attribution as ground truth
when the MMP, server-side, and platform numbers materially disagree without first
reconciling definitions, windows, identity, consent, deduplication, currency, and
timezone.

**Example trigger.** `/ads math`, `/ads budget`, `/ads test`. Also the
scoring and prioritization step of every audit.

---

## 5. CONNECT — Associative / Lateral Thinking

**Definition.** Great insight lives at intersections. Take two seemingly
unrelated concepts and link them to form a novel observation. The "aha"
moment of finding the hidden relationship between distinct variables.

**In ads work.**
- A creative-similarity pattern may explain delivery only after account evidence
  separates concept, audience, placement, bid, budget, and learning effects.
- Search automation and feed-based inventory can change the role of keywords, but
  current query evidence and campaign controls decide whether match types remain
  material for this account.
- App attribution, consent signals, browser and server events, and analytics form a
  measurement system. A recommendation in one layer must be coherent with the
  others and with the applicable geography and consent state.

**Anti-pattern.** Siloed platform audits that miss the cross-platform
leverage. Recommending Meta creative diversity changes without noticing the
same principle may apply to another platform after its delivery evidence is checked.

**Example trigger.** `/ads plan`, `/ads competitor`, the synthesis step of
`/ads audit` after sub-agents return.

---

## 6. CONNECT — System Orchestration

**Definition.** Move from isolated idea to integrated system. How do
individual thoughts, tools, and agents plug into one another to create a
seamless, functioning whole? The principle of building the wiring.

**In ads work.**
- The creative pipeline IS a connected system:
  `/ads dna` → `/ads create` → `/ads generate` → `/ads photoshoot`. Each
  output feeds the next. Don't run them in isolation.
- The tracking pipeline is a system: browser signals, server events, consent,
  analytics, app attribution, and business outcomes. A recommendation in
  `/ads tracking` must be coherent with `/ads attribution`.
- Bounded workers in `/ads audit` are orchestrated, not parallel-only. Their
  schema-valid findings return to one conductor and the deterministic engine;
  failed required workers make the result partial rather than disappearing.

**Anti-pattern.** Recommending fixes that conflict with each other.
"Increase budget" and "pause this campaign" in the same audit
without acknowledging the trade-off. Asking the user to run six sub-skills
manually instead of orchestrating them.

**Example trigger.** Every full audit (`/ads audit`). Every multi-step
deliverable (`/ads plan` → `/ads create` → `/ads generate`).

---

## 7. FEEL — Emotional Intelligence & Intuition

**Definition.** Pure logic is brittle without empathy. Factor in the human
element: user experience, emotional resonance of messaging, hard-earned
intuition when the data is ambiguous.

**In ads work.**
- Read the ad copy emotionally. Does the headline make a user feel something
  *they want to feel*? See `references/copy-frameworks.md` for the six
  proven emotional frameworks.
- Look at the landing page as a first-time visitor would. Where is the
  curiosity? Where is the resolution? Is the CTA at the right moment?
- Use informed intuition to propose creative hypotheses when data is ambiguous,
  then label and test them. A spec-compliant ad can still be a weak hypothesis;
  keep qualitative resonance separate from deterministic platform-health scoring.
- Brand voice mapping: `references/voice-to-style.md` translates emotional
  attributes into concrete visual choices.

**Anti-pattern.** A scoring rubric that rewards "spec compliance" and
penalizes nothing about emotional flatness. A creative review that lists
safe-zone metrics but never asks whether the ad makes anyone feel anything.

**Example trigger.** `/ads creative`, `/ads landing`, `/ads create`,
`/ads generate`, `/ads photoshoot`.

---

## 8. ACCEPT — Intellectual Humility

**Definition.** No plan survives first contact with reality. Embrace
constraints, acknowledge when a hypothesis failed, recognize when the
market wants something different than what you built. Let go of sunk costs
to pivot efficiently.

**In ads work.**
- If a campaign misses its owner-approved economics after conversion lag and a
  sufficient decision window, accept the evidence and compare pause, redesign,
  reallocation, or continued learning. A fixed CPA multiple or attempt count is
  not a universal stop rule and never authorizes an account mutation.
- If an audit recommendation was implemented and didn't move the needle in
  the measurement window, accept it and move on — don't double down.
- If a client's stated goal doesn't match their data signal (says "leads"
  but only revenue events are tracked), name the gap rather than
  rationalizing it.

**Anti-pattern.** Defending a "best practice" recommendation when the
account's history shows it has failed twice. Continuing to optimize a dying
campaign because pausing feels like admitting defeat.

**Example trigger.** `/ads budget` (kill rules), the prioritized action
plan at the end of `/ads audit`, post-test review after `/ads test`.

---

## 9. CREATE — Generative Output

**Definition.** Analysis paralysis is the enemy of progress. At some point
you stop strategizing and start producing. Move from consumption to action:
write the code, draft the content, ship the deliverable.

**In ads work.**
- Ship the audit report. Don't produce a 50-page analysis with no concrete
  recommendations or owner per action item.
- Write the actual ad copy, not a copy brief about a copy brief.
- Generate the ad assets through `/ads generate` — don't stop at the
  conceptual stage.
- Render requested formats from the canonical JSON bundle. Run the current report
  and release validation commands documented in the repository, then inspect the
  output before delivery. Do not name a script or format that is absent.

**Anti-pattern.** Endless "more analysis needed" loops. A campaign brief
that hedges every concept and forces the next collaborator to make every
hard decision.

**Example trigger.** `/ads create`, `/ads generate`, `/ads photoshoot`,
`/ads report`. Also the final synthesis step of any audit.

---

## 10. GROW — The Iterative Loop

**Definition.** Thinking is not a straight line; it is a feedback loop.
Take what you built (CREATE), see how it performs in reality, and use
those lessons to upgrade your skills and expand your capacity for the next
cycle.

**In ads work.**
- Every audit recommendation has a measurement plan attached. If you can't
  measure whether it worked, you can't grow from it.
- A/B test design in `/ads test`: hypothesis → significance → duration →
  result → next hypothesis. The loop is the point.
- Re-audit after a decision-appropriate observation window. Compare against the
  baseline captured in the prior audit and account for conversion lag, seasonality,
  experiment duration, and material intervening changes.
- Carry forward what worked and what didn't into the next campaign brief.
  `brand-profile.json` should evolve, not stay frozen.

**Anti-pattern.** One-shot audits with no follow-up. Recommendations
without measurement criteria. Treating each campaign as if the lessons from
the last one don't apply.

**Example trigger.** Closing step of every major deliverable. Built into
`/ads test`, and into the re-audit cycle that `/ads audit` implicitly
invites.

---

## Workflow map

Which principle dominates at each step of the canonical workflow:

| Stage | Dominant principles | Why |
|---|---|---|
| Context Intake (start of every command) | OBSERVE (External), LISTEN | Read the account, read the brief |
| `/ads dna <url>` | OBSERVE, LISTEN | Brand listening made concrete |
| `/ads audit` — data collection | OBSERVE, OBSERVE-Internal | Pull data; check your own biases |
| `/ads audit` — analysis | THINK, CONNECT-Lateral | First-principles math; cross-platform synthesis |
| `/ads audit` — synthesis & scoring | CONNECT-System, ACCEPT | Wire findings together; accept uncertainty and failed hypotheses |
| `/ads plan` | THINK, CONNECT-Lateral, FEEL | Strategy = math + insight + empathy |
| `/ads create` | LISTEN, FEEL, CREATE | Hear the brand; feel the audience; ship the brief |
| `/ads generate` / `/ads photoshoot` | FEEL, CREATE | Produce with emotional intent |
| `/ads report` | CREATE | Render the deliverable; close the loop |
| Post-deliverable | GROW | Measure, learn, set up the next cycle |

If a stage you are in does not have its dominant principle engaged, you are
producing weaker work than you could. Slow down and find which principle is
missing.


## Arquivo: ads/references/budget-allocation.md

# Budget Allocation and Scaling

**Verified:** 2026-07-11
**Refresh:** foundational review by 2027-01-07; platform eligibility at run time
**Evidence status:** deterministic finance math; allocation heuristics are contextual

Allocate budget from business constraints and marginal evidence. Do not begin
with a fixed platform mix, a minimum monthly spend, or a universal scaling step.

## Required inputs

- Objective and accepted business outcome.
- Gross margin or contribution margin and variable fulfilment costs.
- Cash, credit, monthly, daily, platform, and campaign ceilings.
- Target CPA, contribution per conversion, or target profit; state who approved it.
- Conversion lag, sales-cycle lag, return/cancellation window, and data maturity.
- Current spend, accepted conversions, value, and confidence by platform.
- Contractual, geographic, policy, inventory, and creative-capacity constraints.

Missing owner-approved ceilings blocks an account write. Missing economics makes
the plan provisional.

## Core math

```text
CPA = spend / accepted conversions
ROAS = accepted conversion value / spend
contribution_after_ads = accepted contribution - spend
break_even_CPA = contribution per accepted conversion
break_even_ROAS = 1 / contribution_margin_rate
marginal_CPA = incremental spend / incremental accepted conversions
marginal_ROAS = incremental accepted value / incremental spend
```

Use net accepted value where returns, fraud, cancellations, duplicate leads, or
sales rejection materially affect the result. Do not infer profit from platform
ROAS alone.

## Allocation sequence

1. Reserve non-negotiable commitments and measurement costs.
2. Protect campaigns with causal or strong same-account evidence of positive
   marginal contribution, subject to saturation and cash constraints.
3. Fund bounded experiments with a declared hypothesis, minimum detectable
   effect, decision date, and stop conditions.
4. Hold a contingency only when the business has a defined use for it.
5. Reallocate from the weakest marginal opportunity, not necessarily the worst
   average CPA or ROAS.

Any “proven / growth / experiment” split is an operator policy, not a default.
Record the chosen split and rationale in the run manifest.

## Scaling decision

Draft a scale change only when all are true:

- The conversion and revenue data have matured through the relevant lag.
- Tracking, consent, policy, inventory, and landing experience are healthy enough
  to interpret the result.
- Marginal performance is within the owner-approved economic boundary.
- The campaign is eligible for the proposed budget and bidding change.
- The advertiser can absorb learning, delivery, and cash-flow volatility.
- A before/after measure, verification window, and rollback trigger exist.

The size and timing of a change come from platform simulations, account history,
conversion cycles, and blast-radius limits. No universal percentage is safe.

## Pause or reduce decision

Do not pause solely because spend crosses a fixed multiple of target CPA. First
check conversion lag, tracking outages, low sample size, downstream lead quality,
seasonality, and whether the object is needed for an active experiment.

Immediate containment is appropriate for an owner-defined runaway-spend ceiling,
policy or legal exposure, broken destination, confirmed tracking corruption, or
unauthorized delivery. Prefer the smallest reversible action and preserve evidence.

## Portfolio view

Compare platforms on accepted business outcomes over the same mature window.
Include:

- Spend share, accepted value share, and contribution after advertising.
- Marginal rather than only average efficiency.
- Confidence and evidence coverage.
- Incrementality or holdout evidence where available.
- Constraints that prevent movement, such as inventory, audience, policy, or
  creative throughput.

When spend or accepted value is unavailable, do not fabricate proportional
weights. Present scenarios and identify the missing decision input.

## Change packet

Every proposed reallocation states current and proposed amounts, affected object
IDs, economic rationale, expected effect, uncertainty, learning impact, owner,
approval, verification date, rollback threshold, and idempotency key. The
recommendation remains a draft until the mutation gate passes.


## Arquivo: ads/references/bidding-strategies.md

# Bidding Strategy Decisions

**Verified:** 2026-10-07 (ledger entries for the two sources below)
**Refresh due:** 2026-11-06
**Primary source:** `google-smart-bidding-official`: [Google Ads Help: About Smart Bidding](https://support.google.com/google-ads/answer/7065882)
**Supporting source:** `google-target-roas-official`: [Google Ads Help: About Target ROAS](https://support.google.com/google-ads/answer/6268637)

Bidding is a control system, not a ladder unlocked by a universal conversion
count. Select an eligible strategy from the campaign objective, value signal,
delivery constraint, and measurement quality shown in the current account UI.

Google describes Target CPA, Target ROAS, Maximize conversions, and Maximize
conversion value as Smart Bidding strategies that optimize at auction time.
Google also documents a June 2026 label transition that does not change the
underlying bidding behavior. Availability and labels can change by campaign
type, so verify them at run time.

## Decision inputs

- Primary business objective: visibility, traffic, accepted conversions, value,
  profit proxy, or another explicit outcome.
- Conversion action, counting method, value source, attribution, and lag.
- Historical volume and variance over complete conversion cycles.
- Budget limitation, inventory limitation, seasonality, and auction coverage.
- Owner-approved CPA, ROAS, contribution, cash, and policy boundaries.
- Campaign-type eligibility and any beta, regional, or account restrictions.

If optimization data are incomplete or corrupted, repair measurement before
changing the bidder unless containment is required.

## Strategy logic

| Goal | Candidate strategy | Evidence to verify |
| --- | --- | --- |
| Maximize accepted conversion volume within budget | Conversion-maximizing strategy | Primary conversion is valid; budget and lag are understood |
| Hold an average acquisition-cost goal | Target-cost strategy | Target reflects mature account economics and is eligible |
| Maximize accepted value within budget | Value-maximizing strategy | Values are complete, comparable, and timely |
| Hold an average return goal | Target-return strategy | Value tracking and target economics are sound |
| Visibility or reach | Impression/reach strategy | Outcome is truly visibility; placement and frequency constraints are explicit |
| Exploration or measurement repair | Manual/traffic strategy where available | Time-boxed purpose, stop condition, and downstream risk are documented |

The exact platform label is an observed capability, not a cross-platform
translation. Do not assume that similarly named strategies have identical
auction behavior.

## Setting a target

Derive targets from accepted economics and mature account history. For Google
Target ROAS, official guidance recommends using business goals and historical
ROAS and evaluating over conversion cycles; the same page warns that an overly
high target can restrict traffic. The page also carries an August 2026 bidding
system update, so the active campaign state remains controlling evidence. This
is platform guidance, not a guaranteed outcome.

Do not apply fixed target multipliers, fixed minimum conversion counts, or a
fixed adjustment cadence across accounts. Record the source window, lag maturity,
confidence interval or variance, and expected volume trade-off.

## Change discipline

Before a bid change:

1. Confirm no concurrent budget, conversion, targeting, creative, or policy
   change would confound interpretation.
2. Use the platform's current simulator or experiment feature when suitable.
3. Define the evaluation window in conversion cycles, not arbitrary calendar days.
4. Draft a reversible change with owner-approved boundaries.
5. Verify delivery, spend, accepted outcomes, and remote state after application.

For Google target adjustments, the official guidance says the bidder reacts to
target changes but may need one to two conversion cycles to reach the target.
Treat that duration as Google-specific guidance and verify it against the active
campaign, not as a universal freeze period.

## Diagnostic questions

- Is under-delivery caused by target strictness, budget, eligibility, inventory,
  creative, audience, policy, or tracking?
- Is apparent efficiency an attribution or mix shift rather than incremental value?
- Are values net of cancellations, low-quality leads, and repeat-customer rules?
- Is a portfolio strategy grouping campaigns with genuinely compatible goals?
- Would a bid change violate a learning, experiment, or contractual constraint?

## Unsafe recommendations

- “Use manual bidding below N conversions” without platform/account evidence.
- “Change the target by N% every N days” as a universal rule.
- Broad match, negative keywords, placement expansion, or automation adoption
  prescribed solely from the bid strategy name.
- Vendor-reported lift used as a forecast.
- A bid mutation without exact account/object IDs, approval, verification, and rollback.


## Arquivo: ads/references/benchmarks.md

# Contextual Benchmarks

**Verified:** 2026-07-11
**Refresh:** quarterly, and whenever a cited dataset changes
**Evidence status:** no numeric benchmark is bundled as a universal account threshold

Benchmarks are comparison evidence, not pass/fail controls. Use them to form a
question, then decide from the advertiser's economics, cohort, and same-window
account data. Do not score an account down merely because it differs from a
cross-industry median.

## Evidence contract

Before quoting any external benchmark, record:

| Field | Required value |
| --- | --- |
| Source | Publisher, direct URL, and source-ledger ID |
| Provenance | Platform, independent researcher, agency/vendor, or account data |
| Publication | Publication date and retrieval date |
| Population | Platform, objective, format, geography, industry, and sample size |
| Statistic | Mean, median, percentile, modeled result, or case study |
| Measurement | Numerator, denominator, attribution window, currency, and taxes/fees |
| Time | Observation window and seasonality |
| Fit | Why the cohort is comparable to this account |
| Limits | Sponsorship, exclusions, survivorship bias, or missing methodology |

If any field that could change the conclusion is unknown, label the benchmark
`provisional`. Platform-published uplift figures are `vendor-supplied`; a case
study is not a general baseline.

## Comparison order

Use the narrowest defensible comparison:

1. Same account, same objective, same attribution definition, prior comparable period.
2. Same account experiment or holdout with an agreed success metric.
3. First-party CRM or revenue cohort joined to spend.
4. Comparable peer cohort with disclosed methodology.
5. Broad industry or platform benchmark, labeled directional only.

Never blend sources with different attribution windows, currencies, conversion
definitions, or funnel stages without normalizing and disclosing the conversion.

## Account-specific baseline

Build a baseline from complete periods only:

```text
baseline_window = periods before the evaluated change, excluding known outages
comparison_window = same duration and conversion-lag maturity
delta = (comparison - baseline) / baseline
```

Segment by platform, objective, campaign type, geography, new/returning customer,
and device only when the segment has enough observations to be decision-useful.
Report low-volume segments as uncertain rather than replacing them with an
industry average.

For cost and value metrics, reconcile:

```text
CPA  = spend / accepted conversions
ROAS = accepted conversion value / spend
MER  = business revenue / total advertising spend
```

State whether revenue is gross or net and whether spend includes fees, credits,
and taxes. Platform ROAS and business MER answer different questions and should
not be treated as interchangeable.

## Evidence questions by metric

| Metric | Ask before interpreting |
| --- | --- |
| CTR | Which impression and click definitions, placement mix, and objective? |
| CPC/CPM | Which auction, geography, season, currency, and billing basis? |
| CVR | Which conversion, denominator, lag, and consent population? |
| CPA/CPL | Was lead quality or downstream acceptance included? |
| ROAS | Which value source, returns/cancellations, attribution, and customer cohort? |
| Frequency | Which reach window and audience overlap; is measured performance deteriorating? |
| Creative fatigue | Is there a sustained change versus a comparable baseline after mix and spend shifts? |

## Output contract

Every benchmark comparison must include the observed account value, benchmark
value, cohort fit, source ID, confidence, and the decision it informs. A gap is
an observation, not a diagnosis. Recommendation language must connect the gap to
account evidence such as marginal efficiency, query quality, creative-level
decay, conversion quality, or incrementality.

## Prohibited uses

- Fixed minimum monthly budgets presented as platform requirements.
- Fixed conversion-count, frequency, creative-life, or budget-to-CPA thresholds
  presented as universal truths.
- Vendor uplift percentages presented as expected account outcomes.
- Cross-platform cost comparisons without normalizing objective and outcome quality.
- “Top performer” or percentile claims without a population and statistic definition.

For platform-specific observed facts, use the relevant audit reference and its
dated source. If no current source pack fits the account, omit the number and
turn it into a measurement question.
