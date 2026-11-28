# SOP 1 — Auditoria de conta (cliente novo)

Objetivo: em ~20 minutos, saber para onde o dinheiro está indo, o que funciona, o que está quebrado e o que fazer nos próximos 30 dias. É o fluxo que substitui os dois dias de planilha.

Rode os blocos em ordem. Cada bloco é um pedido ao MCP. Vá salvando as respostas — o bloco 8 depende de todos os anteriores.

## Bloco 0 — Contexto (pergunte ao usuário, não ao MCP)

Antes de puxar qualquer número:
- Modelo de negócio e ticket médio
- CPA/CPL considerado saudável hoje, e qual seria o teto
- Margem (para saber qual ROAS é lucro e qual é prejuízo disfarçado)
- Há quanto tempo a conta roda e quem mexia antes
- Categoria especial de anúncio (crédito, emprego, habitação, política)? Muda o que pode ser segmentado

Sem margem declarada, não classifique ROAS como "bom" ou "ruim" — só reporte o número.

## Bloco 1 — Visão geral

> Para a conta [ID]: puxe os últimos 90 dias com investimento total, impressões, alcance, resultados por objetivo, CPM, CTR, custo por resultado e ROAS (quando houver). Quebre por mês para eu ver a tendência.

Procure: a conta está crescendo, estável ou em queda? A queda é de volume ou de eficiência?

## Bloco 2 — Para onde vai o dinheiro

> Liste todas as campanhas ativas e pausadas dos últimos 90 dias com: nome, objetivo, tipo de orçamento (CBO/ABO), valor, gasto no período, resultados e custo por resultado. Depois me mostre o percentual do investimento total por objetivo de campanha.

Esse percentual é o diagnóstico mais rápido que existe. Um cliente que quer venda e tem 40% do orçamento em engajamento tem um problema de alocação, não de criativo.

## Bloco 3 — Estrutura

> Para essas campanhas: quantos conjuntos ativos por campanha, qual a segmentação de cada um, e há sobreposição de público entre conjuntos da mesma campanha?

Procure: fragmentação (muitos conjuntos com orçamento baixo, nenhum sai da fase de aprendizado), públicos disputando o mesmo leilão, campanhas duplicadas esquecidas ligadas.

## Bloco 4 — Volume de criativo vs. investimento

> Me dê, mês a mês nos últimos 90 dias: quantos anúncios novos foram lançados e quanto foi investido no mês. Calcule a razão entre volume de criativos lançados e investimento.

Esse é o bloco mais subestimado. Escalar investimento sem escalar volume de criativo derruba o retorno de forma previsível. Se o investimento subiu muito mais que o número de anúncios novos, o problema não é a otimização — é a esteira de criativo.

## Bloco 5 — Vencedores

> Liste os anúncios dos últimos 90 dias ordenados por gasto total. Para cada um: gasto, resultados, custo por resultado, ROAS, CTR, tempo ativo e link de preview.

Vencedor não é o anúncio de maior ROAS — é o que **aguentou investimento** mantendo o retorno. Um anúncio com 5 vendas a 50x não escala; um com 5.000 vendas a 4x é o ativo da conta. Um bom corte inicial: anúncios que sozinhos levaram 5% ou mais do investimento total do período e ficaram acima da média da conta em custo por resultado.

Tempo ativo também é sinal: ninguém pausa anúncio que está performando.

## Bloco 6 — Sinal e entrega

> Verifique os pixels da conta: eventos configurados, eventos recebidos nos últimos 7 dias e qualidade do sinal. Depois liste anúncios ou conjuntos com erro de entrega, reprovação ou limitação.

Conta com pixel mal configurado invalida toda a otimização acima. Se aparecer problema aqui, ele vira prioridade 1 no plano — antes de qualquer ajuste de criativo.

## Bloco 7 — Catálogo (se e-commerce)

> Verifique o catálogo de produtos: status, itens ativos, itens com erro e vinculação com o pixel.

## Bloco 8 — Consolidação

Só agora monte a saída. Estrutura:

1. **Diagnóstico em três linhas** — o que está acontecendo com essa conta, sem rodeio
2. **Onde o dinheiro está indo** — a tabela de % por objetivo do Bloco 2
3. **O que funciona** — os vencedores do Bloco 5 com o padrão em comum entre eles
4. **O que está quebrado** — pixel, entrega, estrutura, alocação
5. **Plano de 30 dias** — no máximo 5 ações, cada uma com: o que fazer, por quê, qual métrica deve mexer e em quanto tempo
6. **O que não deu para verificar** — contas não liberadas no MCP, dados ausentes, período curto

Cada afirmação do diagnóstico precisa apontar para um número dos blocos anteriores. Se não tem número, é hipótese — marque como hipótese.

Ofereça exportar em PDF/documento para levar à reunião.
