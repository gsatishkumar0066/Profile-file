variable "project_id" { type = string }
variable "region" {
  type    = string
  default = "asia-south1"
}
variable "admin_cidr" {
  type        = string
  description = "Trusted administrator IPv4 CIDR"
  validation {
    condition     = can(cidrnetmask(var.admin_cidr)) && var.admin_cidr != "0.0.0.0/0"
    error_message = "Supply a specific trusted IPv4 CIDR, not the entire internet."
  }
}
