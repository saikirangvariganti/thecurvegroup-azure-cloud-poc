resource "azurerm_service_plan" "plan" {
  name                = "${var.app_service_name}-plan"
  location            = var.location
  resource_group_name = var.resource_group_name
  os_type             = "Linux"
  sku_name            = var.plan_sku
  tags                = var.tags
}

resource "azurerm_linux_web_app" "app" {
  name                      = var.app_service_name
  location                  = var.location
  resource_group_name       = var.resource_group_name
  service_plan_id           = azurerm_service_plan.plan.id
  public_network_access_enabled = false
  https_only                = true
  virtual_network_subnet_id = var.subnet_id

  site_config {
    application_stack {
      python_version = "3.11"
    }
    always_on        = true
    ftps_state       = "Disabled"
    http2_enabled    = true
    minimum_tls_version = "1.2"
  }

  identity {
    type = "SystemAssigned"
  }

  app_settings = {
    "WEBSITES_ENABLE_APP_SERVICE_STORAGE" = "false"
    "KEY_VAULT_URI"                       = "https://${var.key_vault_id}"
    "APPLICATIONINSIGHTS_CONNECTION_STRING" = "@Microsoft.KeyVault(VaultName=${split("/", var.key_vault_id)[8]};SecretName=appinsights-connection-string)"
  }

  tags = var.tags
}

resource "azurerm_role_assignment" "app_key_vault" {
  scope                = var.key_vault_id
  role_definition_name = "Key Vault Secrets User"
  principal_id         = azurerm_linux_web_app.app.identity[0].principal_id
}
