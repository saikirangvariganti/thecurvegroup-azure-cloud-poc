variable "vnet_name" {
  description = "Virtual network name"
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

variable "address_space" {
  description = "Address space for the VNet"
  type        = list(string)
  default     = ["10.0.0.0/16"]
}

variable "aks_subnet_prefix" {
  description = "CIDR for AKS subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "app_subnet_prefix" {
  description = "CIDR for App Service subnet"
  type        = string
  default     = "10.0.2.0/24"
}

variable "pe_subnet_prefix" {
  description = "CIDR for private endpoints subnet"
  type        = string
  default     = "10.0.3.0/24"
}

variable "tags" {
  description = "Resource tags"
  type        = map(string)
  default     = {}
}
