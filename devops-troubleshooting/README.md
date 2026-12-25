# DevOps troubleshooting runbooks

These are independent interview and lab scenarios, not incident reports from an employer.

## One of five Terraform environments fails after a migration

1. Capture the exact failing workspace, resource address, plan output and time. Compare Terraform/provider versions and lock file against a healthy environment.
2. Compare cloud account/project/region, workspace variables, provider aliases and the pipeline identity. A resource existing in the console does not prove the execution identity can read it.
3. For a data-source failure, check the data lookup filters and permissions using a scoped read-only query executed as the pipeline identity. A data source is not normally imported as a managed resource.
4. Review the state and dependency graph read-only (`terraform state list`, `terraform providers`, `terraform plan`). Do not export state widely; it can contain secrets. Use controlled targeted plans only where necessary for diagnosis; run a complete plan afterward.
5. For a missing managed-resource state entry, use declarative import blocks with the correct resource address and identifier, review the plan in CI, and acquire the normal backend lock. Restrict write access, batch reviewed imports, back up state through approved procedures, and verify no unexpected create/delete/replace operations. Never bulk import uncontrolled mappings or modify state directly.

## Kubernetes: ImagePullBackOff

```bash
kubectl -n devops-lab describe pod <pod-name>
kubectl -n devops-lab get events --sort-by=.metadata.creationTimestamp
kubectl -n devops-lab get deployment devops-lab -o yaml
```

Validate the image reference, tag/digest, registry availability, permissions or pull secret and node egress. Do not print credentials. Correct configuration through Git/Helm and verify new Pods become Ready.

## CrashLoopBackOff and readiness failures

```bash
kubectl -n devops-lab describe pod <pod-name>
kubectl -n devops-lab logs <pod-name> --previous
kubectl -n devops-lab rollout status deployment/devops-lab
```

Check exit code, OOMKilled flag, environment/configuration dependencies, application startup and probe configuration. Determine if a failed new release correlates with symptoms. For a known-good prior revision, coordinate a reviewed rollback and verify service endpoints and metrics. Do not delete healthy replicas to force a restart.

## Slow CI/CD pipeline

Measure queue time, checkout, dependency resolution, tests, image build, scans and publish separately. Optimize cache keys, Docker layer ordering and parallel independent checks; avoid caching secrets. Use an ephemeral runner scale set if justified by workload and cost. Preserve mandatory security gates and verify correctness before comparing timing.

## Cloud identity permission errors

Determine whether the failing API call belongs to the build, deploy or runtime identity. Inspect audit logs and exact denied permission. Apply a least-privilege, reviewed role binding at the smallest appropriate resource scope. Avoid broad Owner/Administrator grants, personal credentials and long-lived service account keys.

## Incident communication checklist

Record symptoms and scope, timestamps, impact, recent changes, hypotheses, observations, mitigation, verification and follow-up owners. Separate evidence from assumptions. Use SLO/SLI targets appropriate to the actual service, not invented uptime numbers.
