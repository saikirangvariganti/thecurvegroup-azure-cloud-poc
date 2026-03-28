variable "resource_group_name" {
  description = "Name of the Azure resource group"
  type        = string
  default     = "thecurvegroup-poc-rg"
}

variable "location" {
  description = "Azure region for resources"
  type        = string
  default     = "uksouth"
}

variable "tenant_id" {
  description = "Azure AD tenant ID"
  type        = string
}

variable "subscription_id" {
  description = "Azure subscription ID"
  type        = string
}

variable "aks_node_count" {
  description = "Number of AKS nodes"
  type        = number
  default     = 3
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default = {
    project     = "thecurvegroup-poc"
    environment = "dev"
    managed_by  = "terraform"
    owner       = "cloud-team"
  }
}
