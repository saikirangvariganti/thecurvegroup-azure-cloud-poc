output "resource_group_name" {
  description = "Name of the created resource group"
  value       = azurerm_resource_group.main.name
}

output "aks_cluster_name" {
  description = "AKS cluster name"
  value       = module.aks.cluster_name
}

output "aks_cluster_id" {
  description = "AKS cluster resource ID"
  value       = module.aks.cluster_id
}

output "key_vault_uri" {
  description = "Key Vault URI"
  value       = module.key_vault.key_vault_uri
}

output "key_vault_id" {
  description = "Key Vault resource ID"
  value       = module.key_vault.key_vault_id
}

output "app_service_url" {
  description = "App Service default hostname"
  value       = module.app_service.app_service_url
}

output "vnet_id" {
  description = "Virtual Network resource ID"
  value       = module.vnet.vnet_id
}

output "aks_subnet_id" {
  description = "AKS subnet ID"
  value       = module.vnet.aks_subnet_id
}
