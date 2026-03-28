output "require_tags_assignment_id" {
  description = "Policy assignment ID for required tags"
  value       = azurerm_resource_group_policy_assignment.require_tags.id
}

output "allowed_locations_assignment_id" {
  description = "Policy assignment ID for allowed locations"
  value       = azurerm_resource_group_policy_assignment.allowed_locations.id
}

output "deny_public_access_assignment_id" {
  description = "Policy assignment ID for denying public access"
  value       = azurerm_resource_group_policy_assignment.deny_public_access.id
}
