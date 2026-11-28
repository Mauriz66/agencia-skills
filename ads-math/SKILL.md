---
name: ads-math
description: "Calculate and model paid-media CPA, CPL, CPC, CPM, ROAS, MER, break-even targets, contribution margin, LTV:CAC, impression-share opportunity, budgets, forecasts, and experiment economics. Use for PPC math, ad calculator, break-even analysis, ROAS calculator, CPA calculator, budget forecast, LTV CAC, or MER."
---

> **Uso na agência** (nota acrescentada pelo repositório agencia-skills, não faz parte do original):
> esta skill é do Claude Ads. Fora do Claude Ads completo não existe o núcleo Python
> (`claude_ads_core`), o manifesto de execução, os esquemas JSON nem a pontuação: pule esses
> passos e use o procedimento e as referências como método. Entregue no formato da agência
> (skill `meta-ads-mcp` e arquivos do cliente). Referências citadas como `ads/references/...`
> ficam na skill `ads`, na mesma pasta de skills. Nenhuma mudança na conta sem aprovação.

# Paid Media Financial Model

1. Identify the decision and collect units, currency, period, tax/refund treatment,
   margin, attribution basis, and uncertainty.
2. Show the formula and map every input to an operator value or cited artifact.
3. Validate denominators, sign, missing values, incompatible windows, and unit
   conversions.
4. Calculate base, downside, and upside cases where uncertainty affects the decision.
5. Keep platform-attributed revenue, blended business revenue, cash flow, and
   contribution margin distinct.
6. Return machine-readable inputs, formulas, outputs, sensitivities, and decision
   implications.

Never fabricate missing financial inputs, hide division-by-zero, or present a point
forecast without its assumptions.

