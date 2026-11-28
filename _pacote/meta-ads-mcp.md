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

---

# Arquivos de referência (embutidos)

Quando o texto acima mandar ler um arquivo de referência, use a seção com esse nome abaixo.


## Arquivo: meta-ads-mcp/references/01-auditoria.md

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


## Arquivo: meta-ads-mcp/references/02-criativos.md

# SOP 2 — Vencedores e novos ângulos

Objetivo: parar de criar criativo por achismo. Extrair o padrão do que já performou na conta e transformar isso em briefing de produção.

## Etapa 1 — Definir o que é vencedor nesta conta

Não existe número universal. Defina com o usuário, ou derive da própria conta:

> Me dê a média e a mediana de custo por resultado (e ROAS, se houver) dos anúncios que rodaram nos últimos 30 dias, considerando só os que gastaram acima de [valor mínimo].

O corte então vira: **acima da mediana de eficiência E com gasto relevante**. O gasto mínimo importa porque anúncio com R$80 de gasto e 2 conversões é ruído estatístico, não vencedor.

Guarde a definição por cliente. Ela muda entre contas e muda quando a conta escala.

## Etapa 2 — Puxar os vencedores com o criativo

> Liste os anúncios dos últimos 30 dias que gastaram mais de [X] e ficaram acima de [critério]. Para cada um: gasto, resultados, custo por resultado, CTR, formato (imagem/vídeo/carrossel), texto principal, título, CTA, tempo ativo e link de preview.

Precisa vir o **conteúdo**, não só o número. Sem o texto e o preview não dá para extrair padrão.

## Etapa 3 — Extrair o padrão

Esta etapa é sua, não do MCP. Olhando o conjunto de vencedores, responda:

- **Ângulo** — qual problema ou desejo o anúncio ataca? (dor, prova social, comparação, preço, urgência, identidade, resultado)
- **Hook** — como abre? Os primeiros 3 segundos ou a primeira linha do texto
- **Formato** — estático, vídeo, carrossel, UGC, depoimento
- **CTA** — qual chamada e para onde manda
- **O que se repete entre os vencedores e não aparece nos perdedores**

Esse último ponto é o mais importante e o mais pulado. Compare contra os piores anúncios do mesmo período — o contraste revela o padrão melhor que a lista de vencedores sozinha.

## Etapa 4 — Gerar ângulos novos

Prompt base:

> Com base nesses [N] anúncios vencedores e no padrão que identificamos ([resumo do padrão]), gere 10 novos ângulos criativos para [produto/cliente]. Para cada ângulo: qual dor ou desejo ataca, o hook dos primeiros 3 segundos, o desenvolvimento, o CTA e o formato recomendado. Varie os ângulos de verdade — não quero 10 variações do mesmo conceito.

**Variação real importa.** Dez versões quase idênticas do mesmo criativo não performam melhor que uma; o algoritmo agrupa criativos parecidos e limita a entrega do grupo. O que abre entrega é conceito genuinamente distinto — ângulo diferente, formato diferente, hook diferente. Sempre revise o output com esse filtro: se dois ângulos poderiam virar o mesmo anúncio, corte um.

## Etapa 5 — Roteiro e briefing

> Para os ângulos [1, 3, 7], escreva o roteiro completo em português do Brasil: cena a cena, fala, texto na tela, duração sugerida e sugestão de trilha. Formato para gravação com [criador/cliente/UGC].

E para copy:

> Escreva 5 textos principais e 5 títulos para o ângulo [X], usando como referência de tom os textos dos anúncios vencedores que puxamos.

## Etapa 6 — Concorrência (complementar)

A Biblioteca de Anúncios da Meta é pública. Como usar sem perder o dia:

1. Busque o concorrente, filtre por anúncios ativos
2. Ordene/observe por tempo de veiculação — anúncio ativo há muito tempo é forte indício de que funciona, porque ninguém mantém no ar o que não performa
3. Extraia o **ângulo e a estrutura**, não a arte

Isso é referência de conceito. Recriar layout de concorrente serve de ponto de partida, mas o anúncio ainda precisa ser da marca do cliente, com o produto dele.

## Limites que não se negociam

- Criativo gerado por IA não pode mostrar o produto diferente do que ele é, prometer resultado que não existe ou simular depoimento de pessoa real. Além de derrubar conta, é propaganda enganosa.
- Toda peça gerada por IA passa por revisão humana antes de ir para o ar. Sem exceção.
- Se o cliente é de nicho sensível (saúde, finanças, emagrecimento), revise contra as políticas da Meta antes de produzir, não depois.


## Arquivo: meta-ads-mcp/references/03-diagnostico.md

# SOP 3 — Diagnóstico de queda de performance

Use quando: CPL/CPA subiu, ROAS caiu, "a conta parou de vender", cliente reclamou.

A ordem importa. A maioria dos gestores começa mexendo em público e criativo quando a causa está em outro lugar.

## Passo 1 — Confirmar que a queda é real

> Compare os últimos 14 dias contra os 14 anteriores e contra o mesmo período do mês passado, na conta [ID]: investimento, impressões, CPM, CTR, taxa de conversão, resultados e custo por resultado.

Três armadilhas antes de diagnosticar qualquer coisa:
- **Janela de atribuição** — conversões dos últimos dias ainda estão entrando. Nunca diagnostique os últimos 3 dias.
- **Sazonalidade** — comparar dezembro com janeiro não diz nada
- **Mudança de volume** — se o investimento subiu, uma piora na eficiência é esperada e não é necessariamente um problema

## Passo 2 — Isolar em qual etapa quebrou

O custo por resultado é composto. Descubra qual pedaço se moveu:

| Se subiu | O problema está em |
|---|---|
| CPM | Leilão, público muito restrito, qualidade do anúncio, sazonalidade de leilão |
| CPM estável mas CTR caiu | Criativo — fadiga ou desalinhamento com o público |
| CTR estável mas custo por clique no link caiu | Diferença entre engajamento e intenção — o anúncio chama mas não convence |
| Cliques mantidos e conversões caíram | Fora do Meta: página, oferta, checkout, estoque, atendimento |

Esse último caso é o mais comum e o mais mal diagnosticado. Se cliques estão iguais e conversão caiu, o problema provavelmente não é a campanha.

> Me mostre a evolução diária de CPM, CTR, custo por clique no link e taxa de conversão nos últimos 30 dias.

## Passo 3 — Verificar o sinal antes de culpar o criativo

> Verifique os pixels: eventos recebidos por dia nos últimos 30 dias, qualidade do sinal e se houve queda ou interrupção no recebimento.

Queda de eventos recebidos coincidindo com a queda de performance = problema técnico, não de mídia. Site mudou, tag caiu, consentimento de cookies mudou. Corrija isso antes de tocar em qualquer campanha.

## Passo 4 — Fadiga de criativo

> Para os anúncios ativos: frequência, tempo ativo, e evolução semanal de CTR e custo por resultado desde o lançamento de cada um.

Sinal clássico: frequência subindo, CTR caindo e custo subindo no mesmo anúncio ao longo das semanas. Se os principais anúncios da conta são os mesmos há muito tempo, a conta está vivendo de estoque velho.

## Passo 5 — Razão criativo/investimento

> Nos últimos 90 dias, mês a mês: quantos anúncios novos entraram e quanto foi investido.

Se o investimento cresceu muito mais rápido que a entrada de criativo novo, a queda de eficiência era previsível. Esse é um problema de esteira de produção, e nenhum ajuste de campanha resolve — a solução é o SOP 2.

## Passo 6 — Estrutura e concorrência interna

> Há conjuntos com públicos sobrepostos competindo? Alguma campanha nova entrou no período da queda? Alguma campanha saiu da fase de aprendizado ou voltou para ela?

Edição em campanha estável reinicia aprendizado. Se alguém mexeu em orçamento ou segmentação logo antes da queda, achou.

## Saída

1. **Causa provável**, com o número que sustenta
2. **Causas descartadas**, e por quê — vale tanto quanto a causa encontrada
3. **Ação corretiva**, em ordem de prioridade
4. **O que observar** para saber se funcionou, e em quantos dias

Se os dados não fecharem em uma causa, diga isso e proponha o teste que separa as hipóteses. Chutar causa é pior que admitir dúvida.


## Arquivo: meta-ads-mcp/references/04-subir-campanha.md

# SOP 4 — Subir campanha via MCP

Antes de tudo, a pergunta honesta: **é campanha avulsa e única?** Então o Gerenciador é mais rápido. O MCP compensa quando a estrutura se repete — mesma arquitetura para vários clientes do mesmo nicho, bateria de testes recorrente, ou criação em lote.

## O pedido único

O MCP vai perguntar campo por campo se você deixar. Não deixe. Monte um pedido com tudo definido:

```
Na conta [ID], crie a seguinte estrutura, tudo PAUSADO:

CAMPANHA
- Nome: [convenção de nomenclatura do cliente]
- Objetivo: [vendas / leads / engajamento / tráfego / reconhecimento]
- Orçamento: [CBO na campanha | ABO nos conjuntos]
- Tipo: [diário R$X | vitalício R$X]
- Estratégia de lance: [menor custo | teto de custo R$X | ROAS mínimo X]
- Categoria especial: [nenhuma | crédito | emprego | habitação | social e política]
- Início: [data] / Fim: [data ou nenhuma]

CONJUNTO(S)
- Nome: [...]
- Otimização para: [evento de conversão específico]
- Local de conversão: [site | WhatsApp | formulário nativo | app]
- Público: [detalhado / salvo / semelhante X% / retargeting — especifique]
- Exclusões: [...]
- Localização: [...] / Idade: [...] / Gênero: [...]
- Posicionamentos: [automáticos | manuais: listar]
- Orçamento (se ABO): [...]

ANÚNCIO(S)
- Página do Facebook e conta do Instagram: [...]
- Formato: [imagem única | vídeo | carrossel]
- Criativos: [referência dos arquivos]
- Texto principal: [...]
- Título: [...] / Descrição: [...]
- CTA: [...]
- Destino: [URL com UTMs completas]
- Melhorias com IA da Meta: [ativar | desativar]

Antes de criar, me mostre o resumo do que vai ser criado e espere minha confirmação.
```

## Checklist antes de confirmar

- [ ] Conta certa. Confira o ID, não o nome — nomes se repetem entre clientes
- [ ] Objetivo corresponde ao resultado que o cliente quer de fato
- [ ] Evento de otimização é o evento certo (não "visualização de página" quando o objetivo é compra)
- [ ] URL de destino abre, é a página certa e as UTMs estão completas
- [ ] Orçamento e teto: confira a ordem de grandeza. R$500/dia digitado como R$5.000/dia é o erro mais caro que existe
- [ ] Data de término presente se o orçamento é vitalício
- [ ] Categoria especial marcada quando o nicho exige — errar aqui derruba a conta
- [ ] Melhorias com IA da Meta no estado que o cliente autorizou
- [ ] Texto revisado por humano: sem erro de português, sem promessa que a política proíbe

## Depois de criar — o que o MCP não fez

Verifique no Gerenciador e reporte ao usuário:

- **Programação de anúncios (dayparting)** — se a campanha só deve rodar em certos dias/horários, isso normalmente precisa ser configurado na mão, em orçamento vitalício
- **Nomenclatura** — o MCP pode nomear pelo nome do arquivo. Padronize
- **Prévia em cada posicionamento** — feed, stories e reels cortam de formas diferentes
- **Pixel e evento** disparando corretamente na página de destino

Só depois disso, ative — e ative com o "pode subir" explícito do usuário.

## Escalar mantendo prova social

Quando um anúncio vence e você quer levá-lo para outro conjunto ou campanha, duplicar cria um post novo e **zera curtidas, comentários e compartilhamentos**. Para escalar sem perder prova social, use o post existente: pegue o ID da publicação do anúncio vencedor e crie o novo anúncio referenciando esse mesmo post.

> Pegue o ID da publicação do anúncio [nome/ID] e crie um anúncio no conjunto [nome] usando essa publicação existente, para manter a prova social.


## Arquivo: meta-ads-mcp/references/05-relatorio.md

# SOP 5 — Relatório de cliente

O relatório não é um despejo de métricas. É a resposta para três perguntas que o cliente tem na cabeça: **meu dinheiro rendeu? o que vocês fizeram? o que vem agora?**

## Coleta

> Para a conta [ID], período [mês]: investimento total, resultados, custo por resultado, ROAS e receita atribuída. Compare com o mês anterior. Quebre por campanha. Liste os 5 anúncios que mais gastaram com a performance de cada um. Me dê também a evolução semanal do custo por resultado.

Complemente com o que o MCP não sabe: o que a equipe fez no mês (campanhas lançadas, testes rodados, criativos produzidos) e o que aconteceu fora da mídia (promoção, ruptura de estoque, mudança de página, sazonalidade).

## Estrutura

1. **Resultado do mês em uma frase** — número principal e a comparação. Se piorou, a frase diz que piorou. Relatório que esconde queda destrói confiança quando o cliente descobre sozinho.
2. **Números principais** — investimento, resultados, custo por resultado, ROAS, com o mês anterior ao lado
3. **O que aconteceu** — a leitura por trás dos números, ligando o que a equipe fez ao que se moveu
4. **O que funcionou** — os anúncios vencedores, com preview, e o padrão em comum
5. **O que testamos e não funcionou** — e o que se aprendeu. Isso vale mais do que parece: mostra método
6. **Plano do próximo mês** — no máximo 4 ações, cada uma com o resultado esperado
7. **O que precisamos do cliente** — criativos, aprovação, acesso, informação de estoque

## Regras

- Traduza jargão. "CPM" vira "custo para aparecer mil vezes"; "fase de aprendizado" vira uma frase explicando por que os primeiros dias são instáveis
- Todo número tem comparação. Número solto não informa nada
- Se o mês foi ruim, a causa aparece no relatório, não na reunião
- Se algo não pôde ser medido (conta não liberada no MCP, atribuição incompleta, evento com falha), está escrito
- Não prometa número futuro. Descreva a ação e a métrica que ela deve mexer

Ofereça gerar em PDF ou documento formatado para envio.


## Arquivo: meta-ads-mcp/references/06-rotina.md

# SOP 6 — Rotina da agência

O ganho do MCP não vem da análise heroica ocasional. Vem de transformar a varredura diária e semanal em algo de minutos.

## Diária (~10 min, todas as contas)

> Para as contas [lista de IDs]: alguma campanha ou anúncio com erro de entrega, reprovação, limitação ou gasto zerado nas últimas 24h? Alguma conta com gasto muito acima ou abaixo do orçamento diário previsto? Algum pixel parou de receber eventos?

É varredura de exceção, não análise. O objetivo é pegar o que quebrou antes do cliente pegar.

## Semanal (por conta)

1. **Vencedores da semana** — SOP 2, etapas 1 e 2. O que aguentou investimento
2. **Fadiga** — anúncios com frequência subindo e CTR caindo, candidatos a substituição
3. **Razão criativo/investimento** — quantos anúncios novos entraram vs. quanto se investiu. Se a esteira está atrasada em relação ao investimento, isso vira prioridade da semana
4. **Fila de produção** — os ângulos aprovados que precisam virar peça

> Para a conta [ID], semana passada vs. anterior: gasto, resultados, custo por resultado. Quais anúncios entraram, quais foram pausados. Quais anúncios ativos têm frequência acima de [X] com CTR em queda. Quantos anúncios novos entraram nas últimas 4 semanas, semana a semana, contra o investimento de cada semana.

## Mensal

- SOP 5 (relatório) por cliente
- Revisão da definição de "vencedor" de cada conta — quando a conta escala, o corte muda
- Auditoria completa (SOP 1) em qualquer conta que não passa por uma há 90 dias

## Onboarding de cliente novo

1. Acesso à BM e conta de anúncios vinculado ao perfil que autoriza o conector
2. Confirmar que a conta aparece via MCP (nem todas estão liberadas — se não estiver, a operação segue pelo Gerenciador nessa conta até liberar)
3. Coletar o contexto do Bloco 0 do SOP 1 e salvar na pasta do cliente
4. Auditoria completa (SOP 1)
5. Apresentar diagnóstico e plano de 30 dias antes de mexer em qualquer coisa

## Organização de acessos

Mantenha as contas dos clientes vinculadas a **um** perfil que administra a BM, e conecte esse perfil. Ficar trocando de perfil ou logando em contas diferentes para operar gera padrão de acesso irregular e aumenta risco de restrição — além de ser inviável na prática.

Registre por escrito qual perfil autorizou o conector e quais BMs foram liberadas. Quando um cliente sai, revogue.


## Arquivo: meta-ads-mcp/references/prompts.md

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
