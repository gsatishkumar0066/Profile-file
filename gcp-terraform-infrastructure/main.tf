module "network" {
  source = "./modules/network"
  region = var.region
}
resource "google_service_account" "nodes" {
  account_id   = "devops-lab-gke-nodes"
  display_name = "DevOps Lab GKE Node Account"
}
resource "google_project_iam_member" "node_roles" {
  for_each = toset(["roles/logging.logWriter", "roles/monitoring.metricWriter", "roles/monitoring.viewer", "roles/artifactregistry.reader"])
  project  = var.project_id
  role     = each.value
  member   = "serviceAccount:${google_service_account.nodes.email}"
}
resource "google_container_cluster" "lab" {
  name                     = "devops-lab-gke"
  location                 = var.region
  network                  = module.network.network_id
  subnetwork               = module.network.subnet_id
  remove_default_node_pool = true
  initial_node_count       = 1
  deletion_protection      = false # Lab only; review policy for production.
  release_channel { channel = "REGULAR" }
  ip_allocation_policy {
    cluster_secondary_range_name  = "pods"
    services_secondary_range_name = "services"
  }
  private_cluster_config {
    enable_private_nodes    = true
    enable_private_endpoint = false
    master_ipv4_cidr_block  = "172.16.0.0/28"
  }
  master_authorized_networks_config {
    cidr_blocks {
      cidr_block   = var.admin_cidr
      display_name = "authorized-admin"
    }
  }
  workload_identity_config { workload_pool = "${var.project_id}.svc.id.goog" }
}
resource "google_container_node_pool" "lab" {
  name       = "lab-workers"
  cluster    = google_container_cluster.lab.name
  location   = var.region
  node_count = 1 # Per zone for this regional cluster.
  management {
    auto_repair  = true
    auto_upgrade = true
  }
  node_config {
    machine_type    = "e2-standard-2"
    disk_size_gb    = 30
    service_account = google_service_account.nodes.email
    oauth_scopes    = ["https://www.googleapis.com/auth/cloud-platform"]
    workload_metadata_config { mode = "GKE_METADATA" }
  }
  depends_on = [google_project_iam_member.node_roles]
}
output "cluster_name" { value = google_container_cluster.lab.name }
