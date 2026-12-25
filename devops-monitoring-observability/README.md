# Observability lab

Start the sample service and point Prometheus at `127.0.0.1:8080/metrics` when both run directly on the same host. Use the supplied `prometheus.yml`, `alerts.yml` and dashboard JSON. Import `grafana-dashboard.json` into Grafana and select your Prometheus data source. In a Kubernetes deployment use service discovery/ServiceMonitor with the selected monitoring stack rather than this static local address.

Generate service requests to populate `http_requests_total`. A 404 is not a 5xx, so the high 5xx ratio query remains quiet for normal operation. The sample app exposes no latency histogram; do not report percentile latency until the application is instrumented for it. The target-down rule alerts only after two minutes.

Operational checks: inspect `up`, service availability, error trends, deployment events and resource usage; compare against a known deployment change and document remediation.
