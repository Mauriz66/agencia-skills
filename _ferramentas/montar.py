#!/usr/bin/env python3
"""Monta as skills da agência a partir das fontes oficiais no GitHub, na versão travada em fontes.json.

Uso (de dentro de agencia/skills):
  python3 -I _ferramentas/montar.py                       monta tudo na versão travada
  python3 -I _ferramentas/montar.py --atualizar claude-ads v2.2.0
                                                          trava a nova versão e monta
  python3 -I _ferramentas/montar.py --so claude-ads       monta só uma fonte

O que faz:
  1. Baixa cada fonte (git clone raso, na tag travada) para _ferramentas/.cache/ (fora do Git).
  2. Copia as skills listadas para <nome>/, sem scripts executáveis, caches ou arquivos ocultos.
  3. Nas skills marcadas com nota_de_uso, insere a nota da agência logo depois do cabeçalho.
  4. Refaz _pacote/<nome>.md (skill + referências num arquivo só).
  5. Escreve VERSOES.md e mostra o que mudou (git diff --stat).
Skills próprias (meta-ads-mcp, criativo) nunca são tocadas, só empacotadas.
Nada aqui executa código das fontes: elas só são lidas.
"""
import argparse, json, re, shutil, subprocess, sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]           # agencia/skills
FERR = RAIZ / "_ferramentas"
CACHE = FERR / ".cache"
PACOTE = RAIZ / "_pacote"
FONTES = FERR / "fontes.json"
TEXTO = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".html"}

NOTA = """
> **Uso na agência** (nota acrescentada pelo repositório agencia-skills, não faz parte do original):
> esta skill é do Claude Ads. Fora do Claude Ads completo não existe o núcleo Python
> (`claude_ads_core`), o manifesto de execução, os esquemas JSON nem a pontuação: pule esses
> passos e use o procedimento e as referências como método. Entregue no formato da agência
> (skill `meta-ads-mcp` e arquivos do cliente). Referências citadas como `ads/references/...`
> ficam na skill `ads`, na mesma pasta de skills. Nenhuma mudança na conta sem aprovação.
"""


def sh(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def baixar(nome, fonte):
    destino = CACHE / f"{nome}@{fonte['versao']}"
    if not destino.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        url = f"https://github.com/{fonte['repo']}.git"
        print(f"  baixando {fonte['repo']} {fonte['versao']}...")
        sh("git", "-c", "advice.detachedHead=false", "clone", "-q", "--depth", "1",
           "--branch", fonte["versao"], url, str(destino))
    return destino


def copiar(origem, destino, ignorar):
    if destino.exists():
        shutil.rmtree(destino)
    def filtro(pasta, nomes):
        fora = set()
        for n in nomes:
            p = Path(pasta) / n
            if n.startswith(".") or n == "__pycache__" or n in ignorar:
                fora.add(n)
            elif p.is_file() and p.suffix.lower() not in TEXTO:
                fora.add(n)                      # nada de script ou binário: só texto
        return fora
    shutil.copytree(origem, destino, ignore=filtro)


def com_nota(arq):
    texto = arq.read_text()
    m = re.match(r"(---\n.*?\n---\n)", texto, re.S)
    if m and NOTA.strip() not in texto:
        texto = m.group(1) + NOTA + texto[m.end():]
        arq.write_text(texto)


def empacotar(pasta, extra=()):
    texto = (pasta / "SKILL.md").read_text().rstrip() + "\n"
    refs = sorted(p for p in pasta.rglob("*") if p.is_file() and p.name != "SKILL.md"
                  and p.suffix.lower() in {".md", ".txt", ".json"})
    if pasta.name.startswith("ads-") and (RAIZ / "ads" / "references").exists():
        # as ads-* leem referências da skill central "ads": embute as que forem citadas
        citadas = sorted(set(re.findall(r"ads/references/([\w.-]+\.md)", texto)))
        refs += [RAIZ / "ads" / "references" / c for c in citadas if (RAIZ / "ads" / "references" / c).exists()]
        for nome in ("thinking-framework.md", *extra):
            if (RAIZ / "ads" / "references" / nome).exists():
                refs.append(RAIZ / "ads" / "references" / nome)
    vistos, unicos = set(), []
    for p in refs:
        if p not in vistos:
            vistos.add(p); unicos.append(p)
    if unicos:
        texto += "\n---\n\n# Arquivos de referência (embutidos)\n\nQuando o texto acima mandar ler um arquivo de referência, use a seção com esse nome abaixo.\n"
        for p in unicos:
            rel = p.relative_to(RAIZ).as_posix()
            texto += f"\n\n## Arquivo: {rel}\n\n" + p.read_text().strip() + "\n"
    PACOTE.mkdir(exist_ok=True)
    (PACOTE / f"{pasta.name}.md").write_text(texto)
    return len(unicos), len(texto)


def escrever_versoes(cfg):
    linhas = ["# Versões em uso", "",
              f"Gerado por `_ferramentas/montar.py` em {date.today():%d/%m/%Y}. Para ver se há versão nova: `python3 -I _ferramentas/verificar.py`.", "",
              "| Fonte | Repositório | Versão travada | Licença | Skills |", "|---|---|---|---|---|"]
    for nome, f in cfg["fontes"].items():
        linhas.append(f"| {nome} | [{f['repo']}](https://github.com/{f['repo']}) | `{f['versao']}` | {f['licenca']} | {', '.join(f'`{s}`' for s in f['skills'])} |")
    for nome, desc in cfg["proprias"].items():
        linhas.append(f"| própria | este repositório | — | MIT | `{nome}`: {desc} |")
    (RAIZ / "VERSOES.md").write_text("\n".join(linhas) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--atualizar", nargs=2, metavar=("FONTE", "TAG"))
    ap.add_argument("--so", metavar="FONTE")
    a = ap.parse_args()
    cfg = json.loads(FONTES.read_text())

    if a.atualizar:
        fonte, tag = a.atualizar
        if fonte not in cfg["fontes"]:
            sys.exit(f"fonte desconhecida: {fonte}")
        print(f"  {fonte}: {cfg['fontes'][fonte]['versao']} -> {tag}")
        cfg["fontes"][fonte]["versao"] = tag
        FONTES.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")

    for nome, f in cfg["fontes"].items():
        if a.so and a.so != nome:
            continue
        base = baixar(nome, f)
        for skill, caminho in f["skills"].items():
            origem = base / caminho
            if not (origem / "SKILL.md").exists():
                print(f"  ! {skill}: não existe em {f['repo']} {f['versao']} ({caminho})"); continue
            copiar(origem, RAIZ / skill, set(f.get("ignorar", [])))
            if f.get("nota_de_uso"):
                com_nota(RAIZ / skill / "SKILL.md")
        for t in f.get("trocas", []):
            arq = RAIZ / t["arquivo"]
            if arq.exists():
                texto = arq.read_text()
                if t["de"] in texto:
                    arq.write_text(texto.replace(t["de"], t["para"]))
                elif t["para"] not in texto:
                    print(f"  ! troca não aplicada em {t['arquivo']}: o texto original mudou; revise fontes.json")

    extras = {k: v for f in cfg["fontes"].values() for k, v in f.get("pacote_extra", {}).items()}
    todas = [s for f in cfg["fontes"].values() for s in f["skills"]] + list(cfg["proprias"])
    for skill in todas:
        if (RAIZ / skill / "SKILL.md").exists():
            n, tam = empacotar(RAIZ / skill, extras.get(skill, ()))
            print(f"  ok {skill}: {n} referência(s), pacote {tam // 1024} KB")
    escrever_versoes(cfg)

    try:
        print("\nO que mudou desde o último commit:\n" + (sh("git", "add", "-N", ".", cwd=RAIZ) or "") +
              (sh("git", "diff", "--stat", cwd=RAIZ) or "  nada"))
    except Exception:
        pass
    print("\nRevise a mudança (git diff) antes de publicar: git add -A && git commit && git push")


if __name__ == "__main__":
    main()
