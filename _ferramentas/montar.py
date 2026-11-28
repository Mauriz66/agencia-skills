#!/usr/bin/env python3
"""Monta as skills da agência a partir das fontes e gera as versões de arquivo único.

Uso: python3 -I skills/_ferramentas/montar.py   (rodar de dentro de ~/Documents/agencia)

- skills/<nome>/            pasta completa (SKILL.md + references/), igual ao padrão Agent Skills
- skills/_pacote/<nome>.md  a mesma skill num arquivo só, com as referências embutidas,
                            para colar em "Importar uma habilidade" de qualquer app
As skills ads-* dependiam da pasta compartilhada ads/references; aqui cada uma leva só o que usa.
"""
import re, shutil, sys
from pathlib import Path

ORIGEM = Path.home() / ".claude" / "skills"
BASE = Path(__file__).resolve().parents[1]          # agencia/skills
PACOTE = BASE / "_pacote"

SKILLS = ["meta-ads-mcp", "ads-meta", "ads-budget", "ads-creative", "ads-math",
          "ad-creative", "copywriting", "offers", "marketing-psychology",
          "ab-testing", "product-marketing", "criativo"]

def copiar(nome):
    src, dst = ORIGEM / nome, BASE / nome
    if not (src / "SKILL.md").exists():
        print(f"  ! {nome}: não encontrada em {src}"); return None
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", ".*"))
    texto = (dst / "SKILL.md").read_text()
    # referências da pasta compartilhada ads/ -> cópia própria
    usadas = sorted(set(re.findall(r"ads/references/([\w.-]+\.md)", texto)))
    if "benchmarks.md" in texto and "benchmarks.md" not in usadas and (ORIGEM/"ads/references/benchmarks.md").exists():
        usadas.append("benchmarks.md")
    if usadas:
        (dst / "references").mkdir(exist_ok=True)
        for arq in usadas:
            shutil.copy2(ORIGEM / "ads" / "references" / arq, dst / "references" / arq)
        texto = texto.replace("ads/references/", "references/")
        (dst / "SKILL.md").write_text(texto)
    return dst

def empacotar(pasta):
    texto = (pasta / "SKILL.md").read_text().rstrip() + "\n"
    refs = sorted(p for p in pasta.rglob("*") if p.is_file() and p.name != "SKILL.md" and p.suffix in (".md", ".txt", ".json"))
    if refs:
        texto += "\n---\n\n# Arquivos de referência (embutidos)\n\nQuando o texto acima mandar ler `references/<arquivo>`, use a seção com esse nome abaixo.\n"
        for p in refs:
            rel = p.relative_to(pasta).as_posix()
            texto += f"\n\n## Arquivo: {rel}\n\n" + p.read_text().strip() + "\n"
    (PACOTE / f"{pasta.name}.md").write_text(texto)
    return len(refs), len(texto)

def main():
    PACOTE.mkdir(parents=True, exist_ok=True)
    for nome in SKILLS:
        pasta = copiar(nome)
        if pasta:
            n, tam = empacotar(pasta)
            print(f"  ok {nome}: {n} referência(s), pacote {tam//1024} KB")

if __name__ == "__main__":
    sys.exit(main())
