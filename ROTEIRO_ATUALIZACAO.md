# Roteiro de atualização da distribuição

A cada nova versão do Meu Fichário, nesta ordem:

1. **Build e testes** — suíte verde, APK assinado com a mesma chave,
   nome `MeuFichario-vX.YZ.apk`; anotar tamanho e SHA-256.
2. **GitHub Release** — tag `vX.YZ`, título "Meu Fichário vX.YZ",
   notas da versão e o APK anexado. Copiar a URL direta do asset
   (host permitido pela atualização segura do app).
3. **Página oficial** — rodar:
   `python3 atualizar-versao.py --versao X.YZ --url <URL_DO_APK> --apk <caminho_do_apk> --notas "<notas>"`
   (o script calcula tamanho/SHA-256 do arquivo e atualiza
   `index.html`, `README.md` e `CHANGELOG.md`).
   Commit + deploy no Cloudflare Pages; testar o botão no celular.
4. **Aviso dentro do app** — Firestore `appInfo/version`:
   `latestVersionCode`, `latestVersionName`, `apkUrl` (mesma URL),
   `notes`, `sha256`. Conferir relendo o documento.
5. **Convite de amigo** — `appInfo/config.installUrl` continua
   apontando para a página oficial (não muda por versão).
6. **Espelhos** — subir o mesmo APK no itch.io e Uptodown,
   atualizar notas; nunca APK diferente entre canais.
7. **E-mail** — só para quem aceitou receber, modelo aprovado,
   sem link direto de APK (mandar abrir o app e tocar na faixa).
8. **Registro** — anotar versão/hash/data no histórico do projeto.

Regras: nunca publicar código-fonte, keystore ou senhas neste
repositório/página; nunca link inventado/morto; se um canal cair,
a página oficial continua sendo a fonte da verdade.
