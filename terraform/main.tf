terraform {
  required_version = ">= 1.5.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.80"
    }
  }
  backend "azurerm" {
    resource_group_name  = "tfstate-rg"
    storage_account_name = "thecurvegrouptfstate"
    container_name       = "tfstate"
    key                  = "azure-cloud-poc.tfstate"
  }
}

provider "azurerm" {
  features {
    key_vault {
      purge_soft_delete_on_destroy = true
    }
  }
}

resource "azurerm_resource_group" "main" {
  name     = var.resource_group_name
  location = var.location
  tags     = var.tags
}

module "vnet" {
  source              = "./modules/vnet"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  vnet_name           = "thecurvegroup-vnet"
  address_space       = ["10.0.0.0/16"]
  aks_subnet_prefix   = "10.0.1.0/24"
  app_subnet_prefix   = "10.0.2.0/24"
  pe_subnet_prefix    = "10.0.3.0/24"
  tags                = var.tags
}

module "key_vault" {
  source              = "./modules/key_vault"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  key_vault_name      = "thecurvegroup-kv"
  tenant_id           = var.tenant_id
  subnet_id           = module.vnet.pe_subnet_id
  vnet_id             = module.vnet.vnet_id
  tags                = var.tags
}

module "aks" {
  source              = "./modules/aks"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  cluster_name        = "thecurvegroup-aks"
  dns_prefix          = "thecurvegroup"
  node_count          = var.aks_node_count
  vm_size             = "Standard_DS2_v2"
  subnet_id           = module.vnet.aks_subnet_id
  key_vault_id        = module.key_vault.key_vault_id
  tags                = var.tags
}

module "app_service" {
  source              = "./modules/app_service"
  resource_group_name = azurerm_resource_group.main.name
  location            = azurerm_resource_group.main.location
  app_service_name    = "thecurvegroup-app"
  plan_sku            = "P1v3"
  subnet_id           = module.vnet.app_subnet_id
  key_vault_id        = module.key_vault.key_vault_id
  tags                = var.tags
}

module "policy" {
  source              = "./modules/policy"
  resource_group_name = azurerm_resource_group.main.name
  subscription_id     = var.subscription_id
  tags                = var.tags
}
