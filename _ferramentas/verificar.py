#!/usr/bin/env python3
"""Confere se as fontes das skills têm versão nova. Só lê: não baixa nem muda nada.

Uso (de dentro de agencia/skills):  python3 -I _ferramentas/verificar.py
Saída: um resumo no terminal e o arquivo ATUALIZACOES.md com a situação de cada fonte,
o link do changelog e o comando para atualizar. Sem internet, diz isso e sai sem erro.
"""
import json, re, urllib.request
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CFG = json.loads((RAIZ / "_ferramentas" / "fontes.json").read_text())


def api(caminho):
    req = urllib.request.Request(f"https://api.github.com/{caminho}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "agencia-skills-verificar"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def numeros(tag):
    return tuple(int(x) for x in re.findall(r"\d+", tag)[:3])


def ultima(repo):
    try:
        rel = api(f"repos/{repo}/releases/latest")
        return rel["tag_name"], rel.get("published_at", "")[:10], rel.get("html_url", "")
    except Exception:
        tags = api(f"repos/{repo}/tags?per_page=30")
        tag = max((t["name"] for t in tags), key=numeros)
        return tag, "", f"https://github.com/{repo}/releases/tag/{tag}"


def main():
    linhas = ["# Atualizações das skills", "", f"Verificado em {date.today():%d/%m/%Y}.", "",
              "| Fonte | Em uso | Mais nova | Situação | Notas da versão |", "|---|---|---|---|---|"]
    resumo, novas = [], []
    for nome, f in CFG["fontes"].items():
        try:
            tag, quando, url = ultima(f["repo"])
        except Exception as e:
            linhas.append(f"| {nome} | `{f['versao']}` | ? | sem resposta do GitHub ({type(e).__name__}) | |")
            resumo.append(f"{nome}: não deu para verificar"); continue
        if numeros(tag) > numeros(f["versao"]):
            salto = "grande (muda o formato)" if numeros(tag)[0] > numeros(f["versao"])[0] else "normal"
            linhas.append(f"| {nome} | `{f['versao']}` | `{tag}` {quando} | ⚠️ versão nova, salto {salto} | [ver]({url}) |")
            novas.append((nome, tag)); resumo.append(f"{nome}: {f['versao']} -> {tag} disponível")
        else:
            linhas.append(f"| {nome} | `{f['versao']}` | `{tag}` | ✅ em dia | |")
            resumo.append(f"{nome}: em dia ({f['versao']})")
    if novas:
        linhas += ["", "## Como atualizar", "",
                   "1. Leia as notas da versão (link acima). Salto grande pede revisão com calma.",
                   "2. Rode, de dentro de `agencia/skills`:"]
        linhas += [f"   - `python3 -I _ferramentas/montar.py --atualizar {n} {t}`" for n, t in novas]
        linhas += ["3. Confira o `git diff` e teste um bot com a skill nova antes de publicar.",
                   "4. Publique: `git add -A && git commit -m \"atualiza skills\" && git push`."]
    (RAIZ / "ATUALIZACOES.md").write_text("\n".join(linhas) + "\n")
    print("\n".join(resumo))
    print(f"\nRelatório: {RAIZ / 'ATUALIZACOES.md'}")


if __name__ == "__main__":
    main()
