# Checklist de lançamento — distribuição gratuita

Estratégia (ver `../PLANO_PUBLICACAO_GRATUITA.md`): página oficial
Cloudflare Pages + APK no GitHub Releases, beta fechado primeiro,
espelhos itch.io/Uptodown depois. Play Store fora por decisão do Yuri.

## Antes de qualquer link público
- [ ] Yuri fez backup offline da chave de assinatura + senhas
- [ ] Regras do Firestore (v1.51 endurecidas) publicadas e conferidas
- [ ] APK final testado no S20 FE (matriz P0) e hash registrado
- [ ] Screenshots limpos (sem dados pessoais) para página/lojas
- [ ] Capa itch.io 630×500 a partir da logo M6

## Contas (criar com zahzionstudio@gmail.com — Yuri aprova cada uma)
- [ ] GitHub — repositório público só de distribuição (este conteúdo)
- [ ] Cloudflare Pages — publicar esta pasta como site estático
- [ ] Android — conta gratuita de distribuição limitada (beta, até 50 aparelhos)
- [ ] itch.io — página do app (textos em `textos/itch-io.md`)
- [ ] Uptodown — ficha do app (textos em `textos/uptodown.md`)

## Publicar a versão
- [ ] Release no GitHub com tag `vX.YZ` e APK `MeuFichario-vX.YZ.apk`
- [ ] Rodar `atualizar-versao.py` (versão, URL, tamanho, SHA-256, notas)
- [ ] Deploy da página e conferir botão de download no celular
- [ ] Firestore `appInfo/version` atualizado (aviso dentro do app)
- [ ] Firestore `appInfo/config.installUrl` = URL da página oficial
- [ ] Espelhos itch.io/Uptodown com o mesmo APK e hash
- [ ] E-mail de atualização só para quem aceitou (modelo aprovado, sem link direto de APK)

## Beta → público
- [ ] Beta fechado com conhecidos; coletar bugs pelo e-mail do studio
- [ ] Conferir verdade de cada bug antes de mexer no app
- [ ] Abrir divulgação (TikTok) só com instalação redonda
- [ ] Monitorar pedidos de remoção/IP e suporte; responder pelo zahzionstudio@gmail.com
