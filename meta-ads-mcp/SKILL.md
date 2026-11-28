---
name: meta-ads-mcp
description: "Operação de tráfego pago no Meta Ads via MCP oficial da Meta, para agência que gerencia várias contas de cliente. Use quando o usuário pedir auditoria de conta, análise de campanhas, achar criativos vencedores, gerar novos ângulos criativos, diagnosticar queda de performance, subir campanha, montar relatório de cliente ou rodar a rotina semanal. Dispara em: auditar conta, analisar campanha, meta ads, facebook ads, tráfego pago, criativo vencedor, ângulo criativo, CPL subiu, ROAS caiu, relatório do cliente, subir campanha."
---

# Meta Ads via MCP — Operação de Agência

Fonte de dados: conector `meta-ads` (MCP oficial da Meta, `https://mcp.facebook.com/ads`).
Se o conector não estiver ativo, pare e avise — não invente números nem trabalhe com dados colados sem dizer que a fonte mudou.

## Regra zero: sempre confirme a conexão antes de analisar

Primeira mensagem de qualquer sessão nova, sempre:

> Via MCP da Meta: liste as contas de anúncio disponíveis com ID, nome e status.

O MCP da Meta é beta e **não libera todas as contas do portfólio**. É comum ter 50 contas na BM e só algumas habilitadas. Se a conta do cliente não aparecer na lista, pergunte explicitamente pelo ID dela antes de concluir que não há acesso — às vezes ela responde por ID direto mesmo sem aparecer na listagem. Se mesmo assim não vier, avise o usuário que aquela conta ainda não foi liberada e que não há como forçar.

Nunca comece a análise em um chat antigo já poluído. Conexão nova = conversa nova.

## Escolha do fluxo

| O que o usuário quer | Leia |
|---|---|
| Cliente novo, primeira leitura da conta | `references/01-auditoria.md` |
| Achar o que está funcionando e gerar novos ângulos | `references/02-criativos.md` |
| CPL/CPA subiu, ROAS caiu, "a conta piorou" | `references/03-diagnostico.md` |
| Subir campanha / estrutura nova | `references/04-subir-campanha.md` |
| Relatório mensal, reunião de cliente | `references/05-relatorio.md` |
| Rotina recorrente da agência | `references/06-rotina.md` |

Prompts prontos para copiar e colar: `references/prompts.md`.

## Princípios que valem em todo fluxo

**Peça tudo de uma vez.** O MCP faz ping-pong: pergunta objetivo, depois CBO/ABO, depois orçamento, depois data. Cada rodada custa tempo. Monte um pedido único com todos os parâmetros já definidos. Isso é o que transforma a tarefa repetitiva em ganho real — se é campanha avulsa e única, o Gerenciador é mais rápido, e vale dizer isso ao usuário.

**A IA não substitui a decisão.** O MCP vai perguntar "CBO ou ABO?", "orçamento diário ou vitalício?". Quem responde é o gestor. Ao apresentar uma recomendação, sempre explicite o critério por trás dela para o usuário poder discordar.

**Nada é publicado sem confirmação humana.** Crie sempre pausado. Antes de ativar qualquer coisa que gasta dinheiro, mostre o resumo completo (conta, campanha, objetivo, público, orçamento, criativos, destino) e espere um "pode subir" explícito. Isso vale mesmo com o conector em "sempre permitir".

**Limitações conhecidas do MCP.** Nem tudo que existe no Gerenciador está exposto. Programação de anúncios (dayparting) em orçamento vitalício é o caso mais comum: a campanha sobe, mas o agendamento precisa ser ajustado na mão. Ao terminar qualquer criação, liste o que ficou faltando fazer no Gerenciador em vez de dar a tarefa por concluída.

**Só a via oficial.** Este fluxo usa o MCP oficial da Meta ou a Marketing API oficial. Nunca sugira agregadores de terceiros, automação por navegador em cima do Gerenciador ou qualquer coisa que simule uso humano — é o caminho mais rápido para restrição de conta.

**Não maquiar dado.** Se o MCP devolver erro, dado parcial ou conta sem histórico, diga isso. Um relatório com buraco declarado vale mais que um relatório redondo e inventado.

## Como tratar cada conta

Uma pasta por cliente, com o contexto que a IA não tem como adivinhar: modelo de negócio, ticket médio, margem, CPA/CPL alvo, o que já foi testado e falhou, restrições (nicho sensível, categoria especial de anúncio). Sem isso, toda análise vira genérica. Ao abrir uma conta pela primeira vez, pergunte esses dados e salve.

## Skills de apoio (Claude Ads 2.x e marketingskills)

Estas skills ficam na mesma pasta e entram como método, não como fluxo próprio. Leia a nota "Uso na agência" no topo de cada `ads-*`.

| SOP da agência | Skill de apoio | Referência principal |
|---|---|---|
| 01 Auditoria | `ads-meta` | `ads/references/meta-audit.md`, `meta-ai-stack.md` |
| 02 Criativos | `ads-creative`, `ad-creative` | `ads/references/meta-creative-specs.md` |
| 03 Diagnóstico | `ads-monitor`, `ads-attribution` | `ads/references/conversion-tracking.md` |
| 04 Subir campanha | `ads-optimize` (só rascunho) | `ads/references/mcp-integration.md` |
| 05 Relatório | `ads-math` | `ads/references/benchmarks.md` |
| 06 Rotina | `ads-monitor`, `ads-budget` | `ads/references/budget-allocation.md` |
| Testes | `ads-test`, `ab-testing` | — |
| Rastreamento (CAPI, mensagens) | `ads-server-side-tracking` | `ads/references/conversion-tracking.md` |

O Claude Ads 2.x não dá nota de 0 a 100: a nota da conta é o health score da agência (`processos/health-score.md`). Benchmark só vale depois de conferir objetivo, região, tamanho da amostra e maturidade da conta (regra do próprio Claude Ads).
