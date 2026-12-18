terraform {
  required_providers {
    kind = {
      source  = "tehcyx/kind"
      version = "0.13.0"
    }
  }
}

variable "cluster_name" {
  type    = string
  default = "demo"
}

resource "kind_cluster" "demo" {
  name           = var.cluster_name
  wait_for_ready = true
}

output "endpoint" {
  value = kind_cluster.demo.endpoint
}
