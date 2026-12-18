<p align="center"><img src="assets/demo.gif" alt="ARA 2062 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2062 logo" width="120"></p>

# ARA 2062 — Space Settlement Futures Notebook

**Escenarios de asentamientos en la Luna y Marte con ciclos de recursos — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2062/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 2062 es un cuaderno para esbozar asentamientos en la Luna y Marte: elige el cuerpo, la tripulación, la duración y el cierre de los ciclos de agua, aire y comida, y calcula la masa de reposición por día y en todo el período, el margen de energía, un factor simple de blindaje con regolito, una puntuación de preparación y alertas honestas para los ciclos débiles.

- Matemática de los ciclos de agua, aire y comida con porcentajes de cierre
- Balance de energía y factor de blindaje por cuerpo (Luna vs Marte)
- Interfaz de cúpula con ciclos, trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión y gráfico generado por el código

## Interfaz

![ARA 2062](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. El servidor escucha solo en 127.0.0.1. (Python 3, standard library only)

```bash
./bin/ara2062 demo
./bin/ara2062 scenario exemplo/settlement.json
./bin/ara2062 grafico assets/grafico.svg
./bin/ara2062 serve   # http://127.0.0.1:20620
make check
```

## Demo determinista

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
- `GET /api/demo` → el resultado del escenario fijo de la demo
- `POST /api/scenario` → el JSON de tu escenario; devuelve puntuación, métricas, fases y alertas

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo, la validación, la API JSON y la interfaz trilingüe (paridad de claves EN/PT/ES y enlaces de los README).

## Privacidad

Todo corre en tu máquina: sin nube, sin telemetría, sin peticiones externas. Tus datos nunca salen de 127.0.0.1.

## Límites honestos

Esto es un cuaderno de escenarios, no ingeniería: las tasas de consumo son órdenes de magnitud públicos redondeados, el blindaje es un único factor exponencial y nada aquí dimensiona soporte vital, propulsión o hábitats reales. El diseño real de asentamientos corresponde a ingenieros aeroespaciales cualificados y agencias espaciales.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
