# ML-Driven Auto Stock Replenishment System

**Python · PHP/HTML · XGBoost integration · MLOps · Supply chain automation**

[![Demo checks](https://github.com/DesmondJiaLiangLoh/retail-stock-replenishment-system/actions/workflows/demo.yml/badge.svg)](https://github.com/DesmondJiaLiangLoh/retail-stock-replenishment-system/actions/workflows/demo.yml)

Co-engineered with an IT peer at Segi Fresh, this Python backend and PHP/HTML frontend replaced Excel-based daily stock ordering across marine, vegetables, fruits, dried goods and other product ranges. Suppliers deliver to warehouses, followed by road distribution to stores. Personal ownership included ML engineering and integration, backend, frontend and solution design. Approximately 80% of the product range no longer required manual daily order quantity analysis (historical, self-reported; not independently audited). The objectives were to reduce OOS, overstock and shrinkage; no measured reduction is claimed. The original application source is unavailable.

## Historical architecture and MLOps

The historical MLOps lifecycle included initial training, evaluation and best-model selection; scheduled weekly re-evaluation and tuning; weekly deployment of tuned models; scheduled batch inference and database persistence. Python API acquisition enriched forecasting with weather, geolocation, urban/rural classifications and distance to petrol stations. API providers and libraries are not specified. MLflow was initially used but discontinued. Automated rollback restored the base best model using configured Shrinkage % and Sales % thresholds. Operational email alerts were implemented in the replenishment system. Statistical model drift detection was not implemented. Exact thresholds, KPI definitions, evaluation windows, scheduler, deployment gates and alert triggers are not confirmed.

Replenishment combined forecast demand, safety stock, inventory adjustments, supplier lead time, stock in transit, warehouse allocation, fresh produce shelf life and existing business rules/targets.

![Conceptual architecture](docs/architecture.svg)

[Technical design](docs/design.md) · [ML upstream project](https://github.com/DesmondJiaLiangLoh/retail-demand-forecasting-ml) · [Interactive reference](https://desmondjialiangloh.github.io/replenishment-demo.html)

## Executable reference (not original source)

Python 3.11+ standard library only. From repository root:

```sh
python demo/run.py
python -m unittest discover -s demo -v
php -S 127.0.0.1:8080 -t frontend
```

Open http://127.0.0.1:8080. The PHP frontend reads generated JSON; it does not execute Python or submit real orders. The website runs the same illustrative planning heuristic in JavaScript. The sample forecast series is a snapshot of actual V4 synthetic XGBoost outputs, mapped to fictional products; no live model execution is claimed. The rollback demonstration uses fictional thresholds and KPI inputs, writes an active model pointer and SQLite forecast snapshot, and emits a local alert record rather than sending email. It does not retrain models or implement a production scheduler. No historical data or original application code is included.

## Reference constraints

Daily review coverage = lead time + one day. Demand uses the forecast horizon; stock in transit is assumed eligible within coverage. Warehouse allocation is treated as a cap on order quantity. Shelf life caps target stock using forecast demand; pack rounding is capped downward where necessary. Exceptions are flagged for human review. This is a heuristic, not an optimisation solver or the original algorithm.
