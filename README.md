# G Satish Kumar

### DevOps & Cloud Infrastructure Engineer | 8 years in IT

I focus on building reliable, repeatable cloud infrastructure, automating application delivery, and improving operational visibility. My technical focus is Google Cloud, AWS, Terraform, Kubernetes and CI/CD.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/guntamukkala-satish-kumar-300275a8) [![Portfolio](https://img.shields.io/badge/DevOps-Portfolio-24292f?logo=github&logoColor=white)](https://github.com/gsatishkumar0066/Profile-file)

## Technical focus

| Domain | Tools and practices |
|---|---|
| Cloud infrastructure | GCP, AWS, GKE, EKS, Cloud Run, VPC, IAM |
| Infrastructure as code | Terraform, reusable modules, state management, environment isolation |
| Containers & orchestration | Docker, Kubernetes, Helm, rolling updates, HPA |
| CI/CD & security | GitHub Actions, Jenkins, Cloud Build, Trivy, SonarQube concepts |
| Observability & reliability | Prometheus, Grafana, cloud logging, incident troubleshooting |
| Automation | Python, Bash, Git, Linux |

## Featured engineering portfolio

The following are independent reference implementations and hands-on labs, not employer-owned code or claims of live production deployments.

| Project | What it demonstrates |
|---|---|
| [GCP Terraform foundations](./gcp-terraform-infrastructure) | Custom VPC, private GKE node pools, NAT, IAM and Terraform modules |
| [AWS EKS infrastructure](./aws-eks-infrastructure) | Multi-AZ VPC, private worker nodes, restricted API access |
| [CI/CD and container security](./.github/workflows) | Unit tests, image build, vulnerability gate, artifact publishing |
| [Jenkins delivery](./jenkins-devops-pipeline) | Build, test and Trivy security gate using isolated Jenkins agents |
| [Kubernetes delivery with Helm](./kubernetes-production-patterns) | Health probes, resources, autoscaling, resilience and rollbacks |
| [Cloud Run delivery](./gcp-cloud-run-deployment) | Container build, registry publishing, serverless deployment |
| [Monitoring & SRE](./devops-monitoring-observability) | Metrics, alerting, dashboards and incident diagnosis |
| [Actions Runner Controller](./github-actions-arc-eks) | Isolated runner scale sets and EKS operational considerations |
| [Troubleshooting runbooks](./devops-troubleshooting) | Terraform state, Kubernetes failures, CI performance and IAM |

## Additional application portfolio examples

These supplied projects are included as practice workloads alongside the infrastructure labs.

| Project | What it demonstrates |
|---|---|
| [TaskFlow API](./portfolio-apps/taskflow-api) | Python REST API, SQLite, Docker and automated testing |
| [ExpenseLens CLI](./portfolio-apps/expense-lens-cli) | Python CLI automation, SQLite, CSV exports and automated testing |
| [DevMetrics Dashboard](./portfolio-apps/devmetrics-dashboard) | Responsive static web dashboard and local demo data |

[Application portfolio overview](./portfolio-apps) · [Application CI workflow](./.github/workflows/portfolio-apps-ci.yml)

## Reference architecture

```mermaid
flowchart LR
  Git[Git change] --> Test[Unit tests]
  Test --> Build[Container image]
  Build --> Scan[Security gate]
  Scan --> Registry[Container registry]
  Registry --> K8s[GKE / EKS with Helm]
  Registry --> Run[Cloud Run]
  IaC[Terraform modules] --> K8s
  K8s --> Obs[Metrics and alerts]
  ARC[Ephemeral ARC runners] --> Test
```

## Run the local service

```bash
python -m unittest discover -s app/tests -v
python app/server.py
```

Open `http://localhost:8080/healthz` to check health and `http://localhost:8080/metrics` for metrics.

The sample service is tested locally. Cloud resources are not automatically provisioned; each infrastructure example requires a reviewed plan, a disposable account and a budget. Terraform, Helm, Docker, cloud services and live CI require appropriate tooling and separate validation.

## Engineering principles

- Version infrastructure and deployment configuration; review plans before applying changes.
- Prefer least privilege, short-lived credentials, image scanning, non-root workloads and reproducible builds.
- Measure service health, investigate symptoms using logs and metrics, and document safe rollback paths.
- Separate lab demonstrations from production evidence. Never expose credentials or proprietary source code.
