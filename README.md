# Lab IoT MVP Monorepo

Bootstrap inicial del MVP para digitalizacion y monitoreo de laboratorio.

## Componentes

- `src/common`: esquemas compartidos de telemetria y eventos.
- `src/edge_agent`: parsing serial, queue store-and-forward y contrato MQTT.
- `src/cloud_ingest`: contrato SQL e ingesta cloud base.
- `src/rules_engine`: reglas ASTM y alarmas operativas.
- `src/api_platform`: routing de alertas, API health/KPIs y payload LIMS.
- `src/dashboard_web`: dashboard industrial (layout + contrato visual).

## Verificacion rapida

```powershell
python -m pytest tests/smoke/test_repo_layout.py -q
python -m pytest tests/common/test_schemas.py tests/edge_agent/test_parsers.py tests/edge_agent/test_store_forward.py -q
python -m pytest tests/cloud_ingest/test_repository_sql.py tests/rules_engine/test_rules.py tests/api_platform/test_alert_routing.py tests/api_platform/test_health_and_kpis.py tests/api_platform/test_lims_payloads.py -q
npm --prefix src/dashboard_web run test:contract
powershell -ExecutionPolicy Bypass -File scripts/run_e2e_smoke.ps1
```
