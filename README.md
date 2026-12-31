# Ayanami Bot

[![Testes](https://github.com/Yashirof/ayanami-bot-discord/actions/workflows/testes.yml/badge.svg)](https://github.com/Yashirof/ayanami-bot-discord/actions/workflows/testes.yml)

Bot de Discord que responde com uma imagem quando alguém o menciona. O sorteio só repete uma imagem depois que todas saíram.

- Mencione o bot em qualquer canal, ou use `/imagem`
- Para usar outras imagens, troque os arquivos da pasta `images` (JPG, PNG, GIF ou WebP)

## Como rodar

Precisa do Python 3.11 ou mais novo.

```bash
git clone https://github.com/Yashirof/ayanami-bot-discord ayanami-bot-discord
cd ayanami-bot-discord
python3 -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # preencha o arquivo .env
python main.py
```

Ao convidar o bot, marque os escopos `bot` e `applications.commands` e as permissões *Ver canais*, *Enviar mensagens* e *Anexar arquivos*. O bot não lê o conteúdo das outras mensagens.

## Testes

```bash
pip install pytest
python -m pytest
```

Projeto de fã. A personagem e as imagens pertencem aos seus autores.

## Créditos

A primeira versão teve commits de Julie Suzuya.
