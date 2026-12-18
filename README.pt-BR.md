<p align="center"><img src="assets/demo.gif" alt="ARA 2062 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2062 logo" width="120"></p>

# ARA 2062 — Space Settlement Futures Notebook

**Cenários de assentamentos na Lua e em Marte com ciclos de recursos — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2062/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 2062 é um caderno para esboçar assentamentos na Lua e em Marte: escolha o corpo, a tripulação, a duração e o fechamento dos ciclos de água, ar e comida, e ele calcula a massa de reposição por dia e no período todo, a margem de energia, um fator simples de blindagem com regolito, um placar de prontidão e alertas honestos para os ciclos fracos.

- Matemática dos ciclos de água, ar e comida com percentuais de fechamento
- Balanço de energia e fator de blindagem por corpo (Lua vs Marte)
- Interface de cúpula com ciclos, trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline e gráfico gerado pelo código

## Interface

![ARA 2062](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. O servidor escuta apenas em 127.0.0.1. (Python 3, standard library only)

```bash
./bin/ara2062 demo
./bin/ara2062 scenario exemplo/settlement.json
./bin/ara2062 grafico assets/grafico.svg
./bin/ara2062 serve   # http://127.0.0.1:20620
make check
```

## Demo determinística

```text
ARA 2062 — Space Settlement Futures Notebook (demo, 2026-12-18)
{
  "agente": "ara2062",
  "body": "mars",
  "crew": 24,
  "days": 900,
  "score": 91.4,
  "band": "robust",
  "closure_pct": 89.3,
  "makeup_kg_day": 14.56,
  "makeup_kg_total": 13102.6,
  "power_need_kw": 60.5,
  "power_margin_kw": 34.5,
  "dose_factor": 0.115,
  "metrics": [
    {
…
```

## API JSON local

- `GET /api/health` → `{"ok":true,"agente":"ara2062","porta":20620}`
- `GET /api/demo` → o resultado do cenário fixo da demo
- `POST /api/scenario` → o JSON do seu cenário; retorna placar, métricas, fases e alertas

## Testes

```bash
make check
```

Os testes cobrem o núcleo, a validação, a API JSON e a interface trilíngue (paridade de chaves EN/PT/ES e links dos READMEs).

## Privacidade

Tudo roda na sua máquina: sem nuvem, sem telemetria, sem requisições externas. Suas entradas nunca saem de 127.0.0.1.

## Limites honestos

Isto é um caderno de cenários, não engenharia: as taxas de consumo são ordens de grandeza públicas arredondadas, a blindagem é um único fator exponencial e nada aqui dimensiona suporte de vida, propulsão ou habitats reais. Projeto de assentamento real é trabalho de engenheiros aeroespaciais qualificados e agências espaciais.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
