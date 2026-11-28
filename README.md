# Skills da agência

Esta pasta é a **fonte oficial** das skills que os bots usam. Ela não depende de nenhum app nem de nenhum modelo: cada skill é uma pasta com `SKILL.md` (padrão aberto Agent Skills) e, quando precisa, `references/`.

| Skill | Para quê | Fonte |
|---|---|---|
| `meta-ads-mcp` | SOPs 01 a 06 da agência e o mapa de qual skill usar em cada um | própria |
| `ads` | Núcleo do Claude Ads: método de trabalho e as 38 referências (Meta, Google, medição, políticas, benchmarks) | Claude Ads |
| `ads-meta` | Auditoria Meta: Pixel e CAPI, criativo, públicos, estrutura, automação | Claude Ads |
| `ads-budget` | Verba, lances e escala | Claude Ads |
| `ads-creative` | Auditoria de criativos e fadiga | Claude Ads |
| `ads-math` | Contas: CPA, ROAS, ponto de equilíbrio, LTV:CAC, previsões | Claude Ads |
| `ads-attribution` | Atribuição, janelas e conciliação entre plataformas | Claude Ads |
| `ads-monitor` | Checagem diária ou semanal: ritmo de gasto, entrega, fadiga, rastreamento | Claude Ads |
| `ads-server-side-tracking` | CAPI e eventos de servidor, inclusive venda por mensagem | Claude Ads |
| `ads-test` | Desenho e leitura de testes | Claude Ads |
| `ads-optimize` | Rascunho de mudança na conta (só aplica com aprovação) | Claude Ads |
| `ad-creative` | Ganchos, textos e variações de anúncio | marketingskills |
| `copywriting` | Páginas e textos de venda | marketingskills |
| `offers` | Oferta (equação de valor, garantia, bônus) | marketingskills |
| `marketing-psychology` | Gatilhos e vieses aplicados | marketingskills |
| `ab-testing` | Planejar e ler testes | marketingskills |
| `product-marketing` | Gera o `.agents/product-marketing.md` do cliente | marketingskills |
| `criativo` | Motor de vídeos por código. **Só local**: fica fora do GitHub | própria |

Versões em uso: [VERSOES.md](VERSOES.md). Última verificação de atualização: [ATUALIZACOES.md](ATUALIZACOES.md).

## Três jeitos de um bot usar, do mais simples ao mais automático

1. **Sem instalar nada (qualquer app, qualquer modelo).** O bot tem acesso à pasta `agencia/` e a Essência manda: "antes da tarefa, leia `skills/<nome>/SKILL.md`". Funciona com Claude, Gemini, GPT ou o que for.
2. **Colar no app.** Em `_pacote/` está cada skill num arquivo só, com as referências embutidas. No OpenMausBot: Configurações → Você e seus bots → Habilidades → Importar uma habilidade → colar o conteúdo de `_pacote/<nome>.md`. Depois, na Biblioteca do bot, atribuir.
3. **Importar do GitHub.** Esta pasta é o repositório público [Mauriz66/agencia-skills](https://github.com/Mauriz66/agencia-skills). No campo "Importar" do bot, cole o link do `SKILL.md` da skill, por exemplo `https://github.com/Mauriz66/agencia-skills/blob/main/meta-ads-mcp/SKILL.md`: o app traz a pasta junto. **Nada de cliente entra aqui**: dado de cliente fica em `agencia/clientes/`, fora deste repositório.

## Replicar em outro computador
1. Copie a pasta `agencia/` inteira (pen drive, Drive, Git).
2. No app de bots, crie o bot e preencha pela folha `clientes/<cliente>/CONFIG-OPENMAUSBOT.md`.
3. Escolha um dos três jeitos acima para as skills. Se o caminho da pasta mudar (outro usuário), troque `~/Documents/agencia` nas Essências.

## Atualizar (versões travadas)

As skills de terceiros vêm direto do GitHub de cada projeto, numa versão **travada** em `_ferramentas/fontes.json`. Nada muda sozinho.

1. **Ver se há versão nova** (só lê, não muda nada):
   ```
   python3 -I _ferramentas/verificar.py
   ```
   Escreve `ATUALIZACOES.md` com o que tem de novo, o link das notas da versão e o comando para atualizar. O bot Performance roda isso no dia 1 de cada mês.
2. **Atualizar uma fonte**, depois de ler as notas:
   ```
   python3 -I _ferramentas/montar.py --atualizar claude-ads v2.2.0
   ```
   Baixa a versão, recopia as skills (só arquivos de texto: nenhum script das fontes é copiado ou executado), recoloca a nota de uso, refaz os pacotes e o `VERSOES.md`, e mostra o que mudou.
3. **Conferir e testar:** `git diff`, e uma conversa de teste com um bot usando a skill nova.
4. **Publicar:** `git add -A && git commit -m "atualiza skills" && git push`.

Salto de versão grande (ex.: 2.x para 3.x) costuma mudar o formato: leia com calma e ajuste `fontes.json` (caminhos e lista de skills) se preciso. Para acrescentar ou tirar uma skill, edite a lista da fonte em `fontes.json` e rode `montar.py`.

As skills próprias (`meta-ads-mcp`, `criativo`) são editadas direto na pasta delas; o script só refaz o pacote.

## Licença
MIT. As skills de terceiros mantêm as licenças MIT originais: ver [THIRD_PARTY.md](THIRD_PARTY.md).
