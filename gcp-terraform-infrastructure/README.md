# GCP Terraform: private-node GKE lab

This root configuration uses a reusable network module to build an isolated VPC, secondary Pod and Service ranges, Cloud NAT and a regional private-node cluster. Control plane access is restricted to the supplied public administration CIDR; workload identity and a dedicated node service account reduce credential exposure.

Prerequisites: Terraform 1.6+, an authorized disposable GCP project, billing and Compute/Container/IAM APIs enabled, Application Default Credentials, and an administration CIDR you control (do not use `0.0.0.0/0`).

```bash
cp terraform.tfvars.example terraform.tfvars
# Edit your project_id and admin_cidr.
terraform init
terraform fmt -recursive
terraform validate
terraform plan -out=lab.tfplan
# Review cost and changes before applying in a disposable project.
terraform apply lab.tfplan
```

Terraform uses local state for the lab. A real team should configure a controlled remote GCS backend with state protection and separate environments. GKE and NAT cost money: run `terraform plan -destroy` and review before destroying only the lab's resources. Verify the billing console afterward.
