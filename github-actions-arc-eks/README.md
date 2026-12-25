# GitHub Actions Runner Controller on EKS

Reference configuration for an ephemeral runner scale set on a pre-existing, authorized EKS cluster. A controller reconciles runner resources; a listener requests capacity; each job gets a fresh runner Pod. Use separate node pools/namespaces and scoped repository runner groups for isolation. Never run untrusted public-fork workflows on privileged enterprise runners.

Install the official controller chart and runner scale-set chart from GitHub's OCI registry, using your team's reviewed chart version. Create a least-privilege GitHub App credential Secret through your approved secret management method (not through committed YAML). The supplied values reference `arc-github-app` in the runner namespace; replace the repository URL placeholder.

```bash
helm upgrade --install arc oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set-controller \
  --namespace arc-systems --create-namespace
helm upgrade --install devops-lab-runners oci://ghcr.io/actions/actions-runner-controller-charts/gha-runner-scale-set \
  --namespace arc-runners --create-namespace -f runner-values.yaml
kubectl get pods -n arc-systems
kubectl get pods -n arc-runners
```

`minRunners: 0` reduces idle compute, but cold starts and autoscaler/EC2 capacity can affect queue time. Set `maxRunners` to protect budget and capacity. This basic runner config is suitable for ordinary non-Docker jobs; design a separately reviewed isolated build strategy for Docker-based workflows. Validate actual chart values against the selected version. A GitHub App Secret and compatible RBAC are prerequisites, not included in the repository.
