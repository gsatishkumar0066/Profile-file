variable "region" {
  type    = string
  default = "ap-south-1"
}
variable "admin_cidr" {
  type = string
  validation {
    condition = can(cidrnetmask(var.admin_cidr)) && var.admin_cidr != "0.0.0.0/0"
    error_message = "Use a trusted administrator IPv4 CIDR."
  }
}
