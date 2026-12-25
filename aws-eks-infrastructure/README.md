# AWS EKS lab using Terraform

Reference configuration using the community AWS VPC and EKS modules: two availability zones, public subnets for NAT, private subnets for managed workers, a restricted public control plane endpoint and AWS-managed node groups.

Use Terraform 1.6+, a disposable AWS account, scoped IAM credentials, and a trusted administrator public CIDR. Review module/provider compatibility and create permissions before applying. This example is not a production-certified blueprint. EKS control planes, NAT gateways and EC2 workers incur charges.

```bash
cp terraform.tfvars.example terraform.tfvars
# Replace the documentation-only CIDR with your authorized public CIDR.
terraform init
terraform validate
terraform plan -out=lab.tfplan
# Review the plan and estimated cost before applying.
```

After an authorized apply, configure kubeconfig using `aws eks update-kubeconfig --region <region> --name devops-lab-eks`, verify `kubectl get nodes`, then clean up the lab after use. No infrastructure is automatically provisioned by CI.
