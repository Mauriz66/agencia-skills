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
