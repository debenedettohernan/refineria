# MVP Operations Runbook

## Objective

Validate the end-to-end MVP chain for lab telemetry and alerts.

## Smoke Execution

Run:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/run_e2e_smoke.ps1
```

Expected output:

- `Starting E2E smoke...`
- `PASS: simulated serial -> mqtt -> ingest -> rules -> alerts`

## Incident Notes

- If output is not `PASS`, stop rollout and inspect:
- edge parser inputs
- queue/store-forward backlog
- MQTT broker connectivity
- rules engine payload shape
