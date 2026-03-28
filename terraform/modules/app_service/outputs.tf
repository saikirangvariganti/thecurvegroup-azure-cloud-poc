output "app_service_id" {
  description = "App Service resource ID"
  value       = azurerm_linux_web_app.app.id
}

output "app_service_url" {
  description = "App Service default hostname"
  value       = "https://${azurerm_linux_web_app.app.default_hostname}"
}

output "app_service_principal_id" {
  description = "App Service managed identity principal ID"
  value       = azurerm_linux_web_app.app.identity[0].principal_id
}
