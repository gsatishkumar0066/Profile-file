# Cloud Run build and deployment

This config builds the repository's Dockerfile, pushes the image to an existing Artifact Registry Docker repository, then deploys a private Cloud Run service. Use a disposable project, enabled Cloud Run/Cloud Build/Artifact Registry APIs, and scoped IAM for the chosen build service account. Your runtime service account should be dedicated and have only application-required permissions.

From the portfolio root:

```bash
gcloud builds submit --config=gcp-cloud-run-deployment/cloudbuild.yaml \
  --substitutions=_REGION=asia-south1,_REPOSITORY=lab-images,_SERVICE=devops-lab,_RUNTIME_SA=YOUR_RUNTIME_SA_EMAIL .
```

Create `lab-images` first using an authorized identity. Build deployer must have Artifact Registry writer and narrowly scoped Cloud Run deployment permissions plus `iam.serviceAccounts.actAs` on the runtime account. Configure invocation IAM independently. For a production pipeline, use image digest promotion and an approved vulnerability gate. Cloud Build, registry storage and Cloud Run usage may incur costs. Delete only resources created for this lab.
