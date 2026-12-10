#!/usr/bin/env python3
"""Atualiza versão/URL/tamanho/SHA-256/notas da página e dos docs.

Uso:
  python3 atualizar-versao.py --versao 1.53 \
      --url https://github.com/.../MeuFichario-v1.53.apk \
      --apk ../MeuFichario-v1.53.apk \
      --notas "Logos novas e avatares refeitos."
"""
import argparse, datetime, hashlib, pathlib, re, sys

BASE = pathlib.Path(__file__).resolve().parent

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--versao", required=True)
    p.add_argument("--url", required=True)
    p.add_argument("--apk", required=True)
    p.add_argument("--notas", required=True)
    a = p.parse_args()

    apk = pathlib.Path(a.apk)
    if not apk.is_file():
        sys.exit(f"APK não encontrado: {apk}")
    dados = apk.read_bytes()
    sha = hashlib.sha256(dados).hexdigest()
    mb = len(dados) / 1_000_000
    tamanho = f"{mb:.1f}".replace(".", ",") + " MB"
    hoje = datetime.date.today().strftime("%d/%m/%Y")

    valores = {
        "__VERSAO__": a.versao, "__APK_URL__": a.url,
        "__TAMANHO__": tamanho, "__SHA256__": sha,
        "__NOTAS__": a.notas, "__DATA__": hoje,
    }
    # Campos já preenchidos em releases anteriores (CONFIG do index.html)
    campos_config = {
        "versao": a.versao, "apkUrl": a.url, "tamanho": tamanho,
        "sha256": sha, "notas": a.notas,
    }
    for nome in ["index.html", "README.md", "CHANGELOG.md"]:
        f = BASE / nome
        txt = f.read_text(encoding="utf-8")
        for k, v in valores.items():
            txt = txt.replace(k, v)
        if nome == "index.html":
            for campo, v in campos_config.items():
                txt = re.sub(rf'({campo}:\s*")[^"]*(")',
                             rf'\g<1>{v}\g<2>', txt)
            txt = re.sub(r'(id="versao">)[^<]*(</span>)',
                         rf'\g<1>{a.versao}\g<2>', txt)
            txt = re.sub(r'(id="tamanho">)[^<]*(</span>)',
                         rf'\g<1>{tamanho}\g<2>', txt)
            txt = re.sub(r'(id="sha256">)[^<]*(</code>)',
                         rf'\g<1>{sha}\g<2>', txt)
            txt = re.sub(r'(id="notas">)[^<]*(</p>)',
                         rf'\g<1>{a.notas}\g<2>', txt)
            txt = re.sub(r'(class="versao-txt">)[^<]*(</span>)',
                         rf'\g<1>{a.versao}\g<2>', txt)
            txt = re.sub(r'(id="btn-download" href=")[^"]*(")',
                         rf'\g<1>{a.url}\g<2>', txt)
        if nome == "README.md":
            txt = re.sub(r"(Versão atual: \*\*)[^*]*(\*\*)",
                         rf"\g<1>{a.versao}\g<2>", txt)
            txt = re.sub(r"(SHA-256: `)[^`]*(`)", rf"\g<1>{sha}\g<2>", txt)
        f.write_text(txt, encoding="utf-8")
        print(f"atualizado: {nome}")
    print(f"versão {a.versao} · {tamanho} · sha256 {sha}")
    print("Falta: commit/deploy da página e appInfo/version no Firestore.")

if __name__ == "__main__":
    main()
