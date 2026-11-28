# Skills da agência

Esta pasta é a **fonte oficial** das skills que os bots usam. Ela não depende de nenhum app nem de nenhum modelo: cada skill é uma pasta com `SKILL.md` (padrão aberto Agent Skills) e, quando precisa, `references/`.

| Skill | Para quê |
|---|---|
| `meta-ads-mcp` | SOPs 01 a 06 da agência: auditoria, criativos, diagnóstico, subir campanha, relatório, rotina |
| `ads-meta` | Auditoria Meta com 50 checagens |
| `ads-budget` | Verba e lances |
| `ads-creative` | Auditoria de criativos e fadiga |
| `ads-math` | Contas: CPA, ROAS, ponto de equilíbrio, LTV:CAC |
| `ad-creative` | Escrever ganchos, textos e variações de anúncio |
| `copywriting` | Páginas e textos de venda |
| `offers` | Montar oferta (equação de valor, garantia, bônus) |
| `marketing-psychology` | Gatilhos e vieses aplicados |
| `ab-testing` | Planejar e ler testes |
| `product-marketing` | Gerar o `.agents/product-marketing.md` do cliente |
| `criativo` | Motor de vídeos por código. **Só local**: fica fora do repositório público (`.gitignore`) |

## Três jeitos de um bot usar, do mais simples ao mais automático

1. **Sem instalar nada (qualquer app, qualquer modelo).** O bot tem acesso à pasta `agencia/` e a Essência manda: "antes da tarefa, leia `skills/<nome>/SKILL.md`". Funciona com Claude, Gemini, GPT ou o que for.
2. **Colar no app.** Em `_pacote/` está cada skill num arquivo só, com as referências embutidas. No OpenMausBot: Configurações → Você e seus bots → Habilidades → Importar uma habilidade → colar o conteúdo de `_pacote/<nome>.md`. Depois, na Biblioteca do bot, atribuir.
3. **Importar do GitHub.** Esta pasta é o repositório público [Mauriz66/agencia-skills](https://github.com/Mauriz66/agencia-skills). No campo "Importar" do bot, cole o link do `SKILL.md` da skill, por exemplo `https://github.com/Mauriz66/agencia-skills/blob/main/meta-ads-mcp/SKILL.md`: o app traz a pasta junto. **Nada de cliente entra aqui**: dado de cliente fica em `agencia/clientes/`, fora deste repositório.

## Replicar em outro computador
1. Copie a pasta `agencia/` inteira (pen drive, Drive, Git).
2. No app de bots, crie o bot e preencha pela folha `clientes/<cliente>/CONFIG-OPENMAUSBOT.md`.
3. Escolha um dos três jeitos acima para as skills. Se o caminho da pasta mudar (outro usuário), troque `~/Documents/agencia` nas Essências.

## Atualizar
As skills de terceiros (marketingskills e Claude Ads) vieram de repositórios abertos. Para puxar versões novas que estejam em `~/.claude/skills`, rode de dentro de `agencia/`:
```
python3 -I skills/_ferramentas/montar.py
```
Isso recopia as pastas e refaz os pacotes. Depois, para o GitHub ficar igual: `cd skills && git add -A && git commit -m "atualiza skills" && git push`. Edição feita direto aqui é sobrescrita pelo script: para mudar uma skill de forma permanente, mude a fonte ou tire o nome da lista `SKILLS` do script.

## Licença
MIT. As skills de terceiros mantêm as licenças MIT originais: ver [THIRD_PARTY.md](THIRD_PARTY.md).
