terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}
provider "aws" { region = var.region }
data "aws_availability_zones" "available" { state = "available" }
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"
  name    = "devops-lab-vpc"
  cidr    = "10.40.0.0/16"
  azs             = slice(data.aws_availability_zones.available.names, 0, 2)
  private_subnets = ["10.40.0.0/20", "10.40.16.0/20"]
  public_subnets  = ["10.40.32.0/24", "10.40.33.0/24"]
  enable_nat_gateway = true
  single_nat_gateway = true # Lab cost trade-off, not highly available.
  enable_dns_hostnames = true
  public_subnet_tags  = { "kubernetes.io/role/elb" = "1" }
  private_subnet_tags = { "kubernetes.io/role/internal-elb" = "1" }
}
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 20.0"
  cluster_name = "devops-lab-eks"
  cluster_endpoint_public_access = true
  cluster_endpoint_public_access_cidrs = [var.admin_cidr]
  cluster_endpoint_private_access = true
  enable_cluster_creator_admin_permissions = true # Lab bootstrap only.
  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnets
  eks_managed_node_groups = {
    lab = {
      instance_types = ["t3.medium"]
      min_size = 1
      max_size = 3
      desired_size = 2
    }
  }
}
output "cluster_name" { value = module.eks.cluster_name }
