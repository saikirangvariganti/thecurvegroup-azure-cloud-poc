resource "azurerm_resource_group_policy_assignment" "require_tags" {
  name                 = "require-mandatory-tags"
  resource_group_id    = "/subscriptions/${var.subscription_id}/resourceGroups/${var.resource_group_name}"
  policy_definition_id = "/providers/Microsoft.Authorization/policyDefinitions/871b6d14-10aa-478d-b590-94f262ecfa99"
  description          = "Requires mandatory tags on all resources"
  display_name         = "Require mandatory tags"

  parameters = jsonencode({
    tagName = {
      value = "project"
    }
  })
}

resource "azurerm_resource_group_policy_assignment" "allowed_locations" {
  name                 = "allowed-locations"
  resource_group_id    = "/subscriptions/${var.subscription_id}/resourceGroups/${var.resource_group_name}"
  policy_definition_id = "/providers/Microsoft.Authorization/policyDefinitions/e56962a6-4747-49cd-b67b-bf8b01975c4c"
  description          = "Restricts resource deployment to approved locations"
  display_name         = "Allowed locations"

  parameters = jsonencode({
    listOfAllowedLocations = {
      value = ["uksouth", "ukwest", "northeurope", "westeurope"]
    }
  })
}

resource "azurerm_resource_group_policy_assignment" "deny_public_access" {
  name                 = "deny-public-network-access"
  resource_group_id    = "/subscriptions/${var.subscription_id}/resourceGroups/${var.resource_group_name}"
  policy_definition_id = "/providers/Microsoft.Authorization/policyDefinitions/405c5871-3e91-4644-8a63-58ad0dc596b4"
  description          = "Denies public network access on storage accounts"
  display_name         = "Deny public network access to storage accounts"
}

resource "azurerm_resource_group_policy_assignment" "defender_for_cloud" {
  name                 = "enable-defender-for-cloud"
  resource_group_id    = "/subscriptions/${var.subscription_id}/resourceGroups/${var.resource_group_name}"
  policy_definition_id = "/providers/Microsoft.Authorization/policyDefinitions/8e86a5b6-b9bd-49ab-8a09-3b53d3d6d5c6"
  description          = "Enables Microsoft Defender for Cloud baseline"
  display_name         = "Microsoft Defender for Cloud baseline"
}
