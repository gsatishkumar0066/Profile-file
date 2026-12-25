variable "region" { type = string }
resource "google_compute_network" "lab" {
  name                    = "devops-lab-vpc"
  auto_create_subnetworks = false
}
resource "google_compute_subnetwork" "lab" {
  name                     = "devops-lab-subnet"
  region                   = var.region
  network                  = google_compute_network.lab.id
  ip_cidr_range            = "10.10.0.0/20"
  private_ip_google_access = true
  secondary_ip_range {
    range_name    = "pods"
    ip_cidr_range = "10.20.0.0/16"
  }
  secondary_ip_range {
    range_name    = "services"
    ip_cidr_range = "10.30.0.0/20"
  }
}
resource "google_compute_router" "lab" {
  name    = "devops-lab-router"
  region  = var.region
  network = google_compute_network.lab.id
}
resource "google_compute_router_nat" "lab" {
  name                               = "devops-lab-nat"
  router                             = google_compute_router.lab.name
  region                             = var.region
  nat_ip_allocate_option             = "AUTO_ONLY"
  source_subnetwork_ip_ranges_to_nat = "ALL_SUBNETWORKS_ALL_IP_RANGES"
}
output "network_id" { value = google_compute_network.lab.id }
output "subnet_id" { value = google_compute_subnetwork.lab.id }
