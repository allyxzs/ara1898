<p align="center"><img src="assets/demo.gif" alt="ARA 1898 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1898 logo" width="120"></p>

# ARA 1898 — Glossário de Viagem Trilíngue

**Cartões na mala EN · PT · ES — busque em qualquer idioma, acentos opcionais, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1898/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1898 é um glossário de viagem trilíngue (inglês / português / espanhol) organizado em cartões de mala por categoria — transporte, hospedagem, comida, direções, dinheiro, emergência. A busca ignora acentos nos três idiomas, categorias filtram com pílulas, traduções faltando são sinalizadas e um flashcard determinístico ajuda a treinar.

- Herói mala do glossário com adesivos EN/PT/ES, parede de cartões masonry
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 1898](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1898 demo
./bin/ara1898 search exemplo/glossary.json passagem
./bin/ara1898 grafico assets/grafico.svg
./bin/ara1898 serve   # http://127.0.0.1:18980
make check
```

## Demo determinística

```text
ARA 1898 — Travel Glossary Trilingual (demo, 2026-12-18)
- [transport ] EN ticket                 PT passagem                 ES boleto
- [transport ] EN bus station            PT rodoviária               ES terminal de autobuses
- [transport ] EN one-way                PT só ida                   ES solo ida
- [lodging   ] EN check-in               PT check-in                 ES registro
- [lodging   ] EN single room            PT quarto individual        ES habitación individual
- [lodging   ] EN breakfast included     PT café da manhã incluso    ES desayuno incluido
- [food      ] EN bill, please           PT a conta, por favor       ES la cuenta, por favor
- [food      ] EN without spicy          PT sem pimenta              ES sin picante
- [food      ] EN tap water              PT água da torneira         ES agua del grifo
- [directions] EN straight ahead         PT siga em frente           ES siga derecho
- [directions] EN turn left              PT vire à esquerda          ES gire a la izquierda
- [directions] EN how far is it?         PT qual a distância?        ES ¿a qué distancia está?
- [money     ] EN exchange rate          PT taxa de câmbio           ES tipo de cambio
- [money     ] EN cash                   PT dinheiro vivo            ES efectivo
- [money     ] EN receipt                PT recibo                   ES recibo
- [emergency ] EN I need help            PT preciso de ajuda         ES necesito ayuda
- [emergency ] EN pharmacy               PT farmácia                 ES farmacia
- [emergency ] EN lost passport          PT passaporte perdido       ES pasaporte perdido
18/18 terms · directions 3 · emergency 3 · food 3 · lodging 3 · money 3 · transport 3 · missing 0
```

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | verificação de saúde |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/search` | buscar no glossário (entries próprias opcionais) |

## Testes

```bash
make check
```

unittest Python cobre busca sem acentos, filtros/contagens por categoria, traduções faltando, flashcards, a página trilíngue e os três READMEs.

## Privacidade

Roda só em `127.0.0.1:18980`. Sem rede externa, sem CDN, sem telemetria, sem contas. Seus dados nunca saem da sua máquina.

## Limites honestos

Um glossário de bolso, não um tradutor: o uso regional varia e frases completas pedem contexto. Em situações médicas, jurídicas ou de emergência, procure intérprete qualificado e ajuda oficial.

## Licença

MIT — veja [LICENSE](LICENSE).
