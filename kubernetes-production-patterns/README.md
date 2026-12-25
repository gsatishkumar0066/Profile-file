# Kubernetes / Helm delivery

```bash
helm lint ./chart
helm template devops-lab ./chart
# Use an existing authorized cluster AND an image accessible by its nodes.
helm upgrade --install devops-lab ./chart --namespace devops-lab --create-namespace \
  --set image.repository=YOUR_ACCESSIBLE_REGISTRY/YOUR_IMAGE --set image.tag=YOUR_COMMIT_SHA
kubectl -n devops-lab rollout status deployment/devops-lab
kubectl -n devops-lab get pods,svc,hpa,pdb
```

The chart uses two replicas, rolling updates, startup/readiness/liveness checks, a non-root container, `RuntimeDefault` seccomp, dropped Linux capabilities and resource requests/limits. HPA requires Metrics Server; it is disabled by default. Enable it with `--set autoscaling.enabled=true` when the cluster supports resource metrics. For HPA operation the template omits a fixed replica count. The PDB is enabled only when at least two replicas are intended; for HPA ensure `minReplicas: 2`.

Try a controlled rolling update by changing the image tag, observe rollout status, and use `helm rollback devops-lab <revision> -n devops-lab` if an older release is known-good. For local image testing, load the Docker image into your local cluster and use `image.repository=devops-lab`, `image.tag=local`.
