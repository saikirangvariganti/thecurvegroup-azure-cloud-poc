variable "app_service_name" {
  description = "App Service name"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
}

variable "resource_group_name" {
  description = "Resource group name"
  type        = string
}

variable "plan_sku" {
  description = "App Service Plan SKU"
  type        = string
  default     = "P1v3"
}

variable "subnet_id" {
  description = "Subnet ID for VNet integration"
  type        = string
}

variable "key_vault_id" {
  description = "Key Vault resource ID"
  type        = string
}

variable "tags" {
  description = "Resource tags"
  type        = map(string)
  default     = {}
}
