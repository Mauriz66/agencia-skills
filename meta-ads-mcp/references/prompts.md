# Prompts prontos

Substitua `[...]`. Todos pressupõem o conector `meta-ads` ativo.

## Conexão

**Verificar conexão** (sempre a primeira mensagem de um chat novo)
> Via MCP da Meta: liste todas as contas de anúncio disponíveis com ID, nome, status e moeda.

**Testar conta específica que não apareceu**
> Você tem acesso à conta [ID] via MCP da Meta? Se tiver, me traga nome, status e gasto dos últimos 7 dias.

## Auditoria

**Visão geral rápida**
> Conta [ID], últimos 90 dias: investimento, impressões, CPM, CTR, resultados por objetivo, custo por resultado e ROAS. Quebre por mês.

**Para onde vai o dinheiro**
> Conta [ID], últimos 90 dias: liste as campanhas com objetivo, tipo de orçamento, gasto, resultados e custo por resultado. Depois me mostre o percentual do investimento total por objetivo de campanha.

**Auditoria completa**
> Conta [ID]: faça uma auditoria completa dos últimos 90 dias. Quero: visão geral, distribuição de investimento por objetivo, estrutura de campanhas e conjuntos, volume de criativos lançados por mês contra o investimento de cada mês, os anúncios que mais gastaram com performance de cada um, status do pixel e eventos recebidos, e qualquer erro de entrega ou reprovação. No fim, me dê um diagnóstico em 3 linhas, o que está quebrado em ordem de prioridade e um plano de 30 dias com no máximo 5 ações. Deixe explícito o que não conseguiu verificar.

## Criativo

**Calibrar o corte de vencedor**
> Conta [ID], últimos 30 dias: me dê média e mediana de custo por resultado dos anúncios que gastaram mais de [X].

**Vencedores com conteúdo**
> Conta [ID], últimos 30 dias: anúncios que gastaram mais de [X] e ficaram abaixo de [custo por resultado alvo]. Para cada um: gasto, resultados, custo por resultado, CTR, formato, texto principal, título, CTA, tempo ativo e link de preview.

**Vencedores vs. perdedores**
> Mesma conta e período: me mostre lado a lado os 5 anúncios de melhor e os 5 de pior custo por resultado, com texto e formato de cada um. Quero comparar o que os vencedores têm que os perdedores não têm.

**Novos ângulos**
> Com base nos anúncios vencedores acima e no padrão que identificamos, gere 10 novos ângulos criativos para [cliente/produto]. Para cada um: dor ou desejo que ataca, hook dos 3 primeiros segundos, desenvolvimento, CTA e formato recomendado. Ângulos genuinamente distintos — se dois poderiam virar o mesmo anúncio, descarte um.

**Roteiro**
> Escreva o roteiro completo do ângulo [X] em português do Brasil: cena a cena, fala, texto na tela, duração e sugestão de trilha. Para gravação [UGC / com o cliente / estúdio].

**Copy**
> Escreva 5 textos principais e 5 títulos para o ângulo [X], usando o tom dos anúncios vencedores que puxamos. Respeite os limites de caracteres do Meta.

## Diagnóstico

**Queda de performance**
> Conta [ID]: o custo por [resultado] subiu. Compare os últimos 14 dias contra os 14 anteriores em investimento, CPM, CTR, custo por clique no link, taxa de conversão e custo por resultado. Depois me diga em qual etapa do funil a queda aconteceu e quais causas você consegue descartar com os dados.

**Fadiga**
> Conta [ID]: para os anúncios ativos, me dê frequência, tempo ativo e a evolução semanal de CTR e custo por resultado desde o lançamento de cada um. Quais estão fatigados?

**Esteira de criativo**
> Conta [ID], últimos 90 dias mês a mês: quantos anúncios novos entraram e quanto foi investido. A entrada de criativo acompanhou o crescimento do investimento?

**Sinal**
> Conta [ID]: verifique os pixels — eventos configurados, eventos recebidos por dia nos últimos 30 dias, qualidade do sinal e qualquer interrupção no recebimento.

## Operação

**Varredura diária (multi-conta)**
> Contas [IDs]: alguma campanha ou anúncio com erro de entrega, reprovação, limitação ou gasto zerado nas últimas 24h? Alguma conta gastando muito acima ou abaixo do orçamento diário previsto? Algum pixel parou de receber eventos? Só me reporte o que está fora do normal.

**Fechamento semanal**
> Conta [ID], semana passada vs. anterior: gasto, resultados, custo por resultado. Quais anúncios entraram, quais foram pausados. Anúncios ativos com frequência acima de [X] e CTR em queda. E quantos anúncios novos entraram nas últimas 4 semanas, semana a semana, contra o investimento de cada semana.

**Relatório mensal**
> Conta [ID], mês de [mês]: investimento, resultados, custo por resultado, ROAS e receita atribuída, comparado com o mês anterior. Quebra por campanha. Os 5 anúncios que mais gastaram com performance e preview. Evolução semanal do custo por resultado. Monte no formato do SOP 5, em linguagem para o cliente, sem jargão não explicado.

**Escalar mantendo prova social**
> Pegue o ID da publicação do anúncio [nome/ID] e crie um anúncio no conjunto [nome] usando essa mesma publicação existente, para preservar curtidas e comentários. Deixe pausado.
