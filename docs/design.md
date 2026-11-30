# Historical design and reference boundaries

Co-engineered with an IT peer at Segi Fresh, this Python backend and PHP/HTML frontend replaced Excel-based daily stock ordering across marine, vegetables, fruits, dried goods and other product ranges. Suppliers deliver to warehouses, followed by road distribution to stores. Personal ownership included ML engineering and integration, backend, frontend and solution design. Approximately 80% of the product range no longer required manual daily order quantity analysis (historical, self-reported; not independently audited). The objectives were to reduce OOS, overstock and shrinkage; no measured reduction is claimed. The original application source is unavailable.

The historical MLOps lifecycle included initial training, evaluation and best-model selection; scheduled weekly re-evaluation and tuning; weekly deployment of tuned models; scheduled batch inference and database persistence. Python API acquisition enriched forecasting with weather, geolocation, urban/rural classifications and distance to petrol stations. API providers and libraries are not specified. MLflow was initially used but discontinued. Automated rollback restored the base best model using configured Shrinkage % and Sales % thresholds. Operational email alerts were implemented in the replenishment system. Statistical model drift detection was not implemented. Exact thresholds, KPI definitions, evaluation windows, scheduler, deployment gates and alert triggers are not confirmed.

## Confirmed inputs
Forecast, safety stock, inventory adjustments, supplier lead time, stock in transit, warehouse allocation, fresh produce shelf life, business rules and targets.

## Reconstructed choices
Product/store examples, one-day review interval, warehouse cap, pack sizes, exception rules, SQLite schema and sample KPI thresholds are illustrative. Original database platform, order granularity, supplier order format and actual rule formulas are unknown. No real order submission or email delivery. No statistical drift detection. No ongoing MLflow dependency.

## KPI measurement proposal
Track lost demand, excess inventory, expiry, service level and ordering effort separately. Historical 80% coverage is not a simulated KPI or a labour reduction percentage. Shrinkage % and Sales % rollback definitions must be supplied before production use.
