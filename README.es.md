<p align="center"><img src="assets/demo.gif" alt="ARA 1898 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1898 logo" width="120"></p>

# ARA 1898 — Glosario de Viaje Trilingüe

**Tarjetas en la maleta EN · PT · ES — busca en cualquier idioma, acentos opcionales, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1898/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1898 es un glosario de viaje trilingüe (inglés / portugués / español) organizado en tarjetas de maleta por categoría — transporte, alojamiento, comida, direcciones, dinero, emergencia. La búsqueda ignora acentos en los tres idiomas, las categorías filtran con píldoras, las traducciones faltantes se marcan y una tarjeta determinista ayuda a practicar.

- Héroe maleta del glosario con adhesivos EN/PT/ES, muro de tarjetas masonry
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 1898](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1898 demo
./bin/ara1898 search exemplo/glossary.json passagem
./bin/ara1898 grafico assets/grafico.svg
./bin/ara1898 serve   # http://127.0.0.1:18980
make check
```

## Demo determinista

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

## Entrada de ejemplo

Mira [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | verificación de salud |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/search` | buscar en el glosario (entries propias opcionales) |

## Pruebas

```bash
make check
```

unittest Python cubre búsqueda sin acentos, filtros/conteos por categoría, traducciones faltantes, tarjetas, la página trilingüe y los tres README.

## Privacidad

Funciona solo en `127.0.0.1:18980`. Sin red externa, sin CDN, sin telemetría, sin cuentas. Tus datos nunca salen de tu máquina.

## Límites honestos

Un glosario de bolsillo, no un traductor: el uso regional varía y las frases completas necesitan contexto. En situaciones médicas, legales o de emergencia, busca un intérprete calificado y ayuda oficial.

## Licencia

MIT — mira [LICENSE](LICENSE).
