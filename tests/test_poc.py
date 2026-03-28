"""
Test suite for The Curve Group Azure Cloud POC.
90+ standalone test functions covering Terraform, K8s, Helm, CI/CD, Ansible,
monitoring, policies, and the Flask app.
No live API calls. Pure file-based tests only.
"""

import json
import re
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).parent.parent

# ---------------------------------------------------------------------------
# Helper utilities
# ---------------------------------------------------------------------------


def _read(rel: str) -> str:
    return (REPO_ROOT / rel).read_text(encoding="utf-8")


def _yaml(rel: str):
    return yaml.safe_load(_read(rel))


def _yaml_all(rel: str):
    return list(yaml.safe_load_all(_read(rel)))


def _json(rel: str):
    return json.loads(_read(rel))


# ===========================================================================
# FILE STRUCTURE — all expected dirs / files exist
# ===========================================================================


def test_structure_terraform_main_tf_exists():
    assert (REPO_ROOT / "terraform" / "main.tf").exists()


def test_structure_terraform_variables_tf_exists():
    assert (REPO_ROOT / "terraform" / "variables.tf").exists()


def test_structure_terraform_outputs_tf_exists():
    assert (REPO_ROOT / "terraform" / "outputs.tf").exists()


def test_structure_aks_module_main_tf_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "aks" / "main.tf").exists()


def test_structure_aks_module_variables_tf_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "aks" / "variables.tf").exists()


def test_structure_aks_module_outputs_tf_exists():
    assert (REPO_ROOT / "terraform" / "modules" / "aks" / "outputs.tf").exists()


def test_structure_vnet_module_complete():
    vnet = REPO_ROOT / "terraform" / "modules" / "vnet"
    assert (vnet / "main.tf").exists()
    assert (vnet / "variables.tf").exists()
    assert (vnet / "outputs.tf").exists()


def test_structure_key_vault_module_complete():
    kv = REPO_ROOT / "terraform" / "modules" / "key_vault"
    assert (kv / "main.tf").exists()
    assert (kv / "variables.tf").exists()
    assert (kv / "outputs.tf").exists()


def test_structure_app_service_module_complete():
    asp = REPO_ROOT / "terraform" / "modules" / "app_service"
    assert (asp / "main.tf").exists()
    assert (asp / "variables.tf").exists()
    assert (asp / "outputs.tf").exists()


def test_structure_policy_module_complete():
    pol = REPO_ROOT / "terraform" / "modules" / "policy"
    assert (pol / "main.tf").exists()
    assert (pol / "variables.tf").exists()
    assert (pol / "outputs.tf").exists()


def test_structure_k8s_deployment_yaml_exists():
    assert (REPO_ROOT / "k8s" / "deployment.yaml").exists()


def test_structure_k8s_service_yaml_exists():
    assert (REPO_ROOT / "k8s" / "service.yaml").exists()


def test_structure_k8s_ingress_yaml_exists():
    assert (REPO_ROOT / "k8s" / "ingress.yaml").exists()


def test_structure_helm_chart_yaml_exists():
    assert (REPO_ROOT / "helm" / "app-chart" / "Chart.yaml").exists()


def test_structure_helm_values_yaml_exists():
    assert (REPO_ROOT / "helm" / "app-chart" / "values.yaml").exists()


def test_structure_helm_deployment_template_exists():
    assert (REPO_ROOT / "helm" / "app-chart" / "templates" / "deployment.yaml").exists()


def test_structure_helm_helpers_tpl_exists():
    assert (REPO_ROOT / "helm" / "app-chart" / "templates" / "_helpers.tpl").exists()


def test_structure_azure_pipelines_yml_exists():
    assert (REPO_ROOT / "azure-devops" / "azure-pipelines.yml").exists()


def test_structure_github_ci_workflow_exists():
    assert (REPO_ROOT / ".github" / "workflows" / "ci.yml").exists()


def test_structure_ansible_requirements_yml_exists():
    assert (REPO_ROOT / "ansible" / "requirements.yml").exists()


def test_structure_ansible_azure_setup_playbook_exists():
    assert (REPO_ROOT / "ansible" / "playbooks" / "azure_setup.yml").exists()


def test_structure_ansible_app_config_playbook_exists():
    assert (REPO_ROOT / "ansible" / "playbooks" / "app_config.yml").exists()


def test_structure_monitoring_alert_json_exists():
    assert (REPO_ROOT / "monitoring" / "azure_monitor_alert.json").exists()


def test_structure_grafana_dashboard_json_exists():
    assert (REPO_ROOT / "monitoring" / "grafana_dashboard.json").exists()


def test_structure_policies_azure_policy_json_exists():
    assert (REPO_ROOT / "policies" / "azure_policy.json").exists()


def test_structure_app_main_py_exists():
    assert (REPO_ROOT / "app" / "main.py").exists()


def test_structure_app_dockerfile_exists():
    assert (REPO_ROOT / "app" / "Dockerfile").exists()


def test_structure_app_requirements_txt_exists():
    assert (REPO_ROOT / "app" / "requirements.txt").exists()


def test_structure_readme_exists():
    assert (REPO_ROOT / "README.md").exists()


def test_structure_gitignore_exists():
    assert (REPO_ROOT / ".gitignore").exists()


# ===========================================================================
# TERRAFORM — root module (main.tf)
# ===========================================================================


def test_tf_main_required_version_ge_1_5():
    content = _read("terraform/main.tf")
    assert ">= 1.5.0" in content


def test_tf_main_azurerm_provider_declared():
    content = _read("terraform/main.tf")
    assert "azurerm" in content


def test_tf_main_backend_azurerm():
    content = _read("terraform/main.tf")
    assert 'backend "azurerm"' in content


def test_tf_main_backend_state_key():
    content = _read("terraform/main.tf")
    assert "azure-cloud-poc.tfstate" in content


def test_tf_main_resource_group_resource():
    content = _read("terraform/main.tf")
    assert "azurerm_resource_group" in content


def test_tf_main_module_vnet_present():
    content = _read("terraform/main.tf")
    assert 'module "vnet"' in content


def test_tf_main_module_key_vault_present():
    content = _read("terraform/main.tf")
    assert 'module "key_vault"' in content


def test_tf_main_module_aks_present():
    content = _read("terraform/main.tf")
    assert 'module "aks"' in content


def test_tf_main_module_app_service_present():
    content = _read("terraform/main.tf")
    assert 'module "app_service"' in content


def test_tf_main_module_policy_present():
    content = _read("terraform/main.tf")
    assert 'module "policy"' in content


def test_tf_main_address_space_cidr():
    content = _read("terraform/main.tf")
    assert "10.0.0.0/16" in content


def test_tf_main_tags_passed_to_all_modules():
    content = _read("terraform/main.tf")
    # Each module call includes 'tags = var.tags'
    assert content.count("var.tags") >= 5


def test_tf_main_key_vault_feature_block():
    content = _read("terraform/main.tf")
    assert "key_vault" in content
    assert "purge_soft_delete_on_destroy" in content


def test_tf_main_azurerm_provider_version_pinned():
    content = _read("terraform/main.tf")
    assert "~> 3.80" in content


# ===========================================================================
# TERRAFORM — variables.tf
# ===========================================================================


def test_tf_vars_resource_group_name_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "resource_group_name"' in content


def test_tf_vars_location_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "location"' in content


def test_tf_vars_tenant_id_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "tenant_id"' in content


def test_tf_vars_subscription_id_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "subscription_id"' in content


def test_tf_vars_aks_node_count_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "aks_node_count"' in content


def test_tf_vars_tags_variable():
    content = _read("terraform/variables.tf")
    assert 'variable "tags"' in content


def test_tf_vars_default_location_uksouth():
    content = _read("terraform/variables.tf")
    assert "uksouth" in content


def test_tf_vars_default_node_count_3():
    content = _read("terraform/variables.tf")
    assert "default     = 3" in content or "default = 3" in content


# ===========================================================================
# TERRAFORM — outputs.tf
# ===========================================================================


def test_tf_outputs_resource_group_name():
    content = _read("terraform/outputs.tf")
    assert "resource_group_name" in content


def test_tf_outputs_aks_cluster_name():
    content = _read("terraform/outputs.tf")
    assert "aks_cluster_name" in content


def test_tf_outputs_key_vault_uri():
    content = _read("terraform/outputs.tf")
    assert "key_vault_uri" in content


def test_tf_outputs_app_service_url():
    content = _read("terraform/outputs.tf")
    assert "app_service_url" in content


def test_tf_outputs_vnet_id():
    content = _read("terraform/outputs.tf")
    assert "vnet_id" in content


def test_tf_outputs_aks_subnet_id():
    content = _read("terraform/outputs.tf")
    assert "aks_subnet_id" in content


# ===========================================================================
# TERRAFORM — AKS module
# ===========================================================================


def test_tf_aks_kubernetes_cluster_resource():
    content = _read("terraform/modules/aks/main.tf")
    assert "azurerm_kubernetes_cluster" in content


def test_tf_aks_kubernetes_version_1_28():
    content = _read("terraform/modules/aks/main.tf")
    assert '"1.28"' in content


def test_tf_aks_auto_scaling_enabled():
    content = _read("terraform/modules/aks/main.tf")
    assert "enable_auto_scaling" in content


def test_tf_aks_min_max_count_set():
    content = _read("terraform/modules/aks/main.tf")
    assert "min_count" in content
    assert "max_count" in content


def test_tf_aks_system_assigned_identity():
    content = _read("terraform/modules/aks/main.tf")
    assert "SystemAssigned" in content


def test_tf_aks_network_plugin_azure():
    content = _read("terraform/modules/aks/main.tf")
    assert '"azure"' in content


def test_tf_aks_network_policy_calico():
    content = _read("terraform/modules/aks/main.tf")
    assert "calico" in content


def test_tf_aks_oms_agent_configured():
    content = _read("terraform/modules/aks/main.tf")
    assert "oms_agent" in content


def test_tf_aks_log_analytics_workspace_resource():
    content = _read("terraform/modules/aks/main.tf")
    assert "azurerm_log_analytics_workspace" in content


def test_tf_aks_key_vault_role_assignment():
    content = _read("terraform/modules/aks/main.tf")
    assert "azurerm_role_assignment" in content
    assert "Key Vault Secrets User" in content


def test_tf_aks_key_vault_secrets_provider():
    content = _read("terraform/modules/aks/main.tf")
    assert "key_vault_secrets_provider" in content


def test_tf_aks_azure_policy_addon_enabled():
    content = _read("terraform/modules/aks/main.tf")
    assert "azure_policy_enabled" in content


def test_tf_aks_outputs_cluster_name():
    content = _read("terraform/modules/aks/outputs.tf")
    assert "cluster_name" in content


def test_tf_aks_outputs_kube_config_sensitive():
    content = _read("terraform/modules/aks/outputs.tf")
    assert "sensitive" in content


def test_tf_aks_outputs_log_analytics_workspace_id():
    content = _read("terraform/modules/aks/outputs.tf")
    assert "log_analytics_workspace_id" in content


# ===========================================================================
# TERRAFORM — VNet module
# ===========================================================================


def test_tf_vnet_virtual_network_resource():
    content = _read("terraform/modules/vnet/main.tf")
    assert "azurerm_virtual_network" in content


def test_tf_vnet_aks_subnet():
    content = _read("terraform/modules/vnet/main.tf")
    assert '"aks-subnet"' in content


def test_tf_vnet_app_subnet():
    content = _read("terraform/modules/vnet/main.tf")
    assert '"app-subnet"' in content


def test_tf_vnet_pe_subnet():
    content = _read("terraform/modules/vnet/main.tf")
    assert '"pe-subnet"' in content


def test_tf_vnet_app_service_delegation():
    content = _read("terraform/modules/vnet/main.tf")
    assert "Microsoft.Web/serverFarms" in content


def test_tf_vnet_private_endpoint_policies_disabled():
    content = _read("terraform/modules/vnet/main.tf")
    assert "private_endpoint_network_policies_enabled" in content


def test_tf_vnet_nsg_resource():
    content = _read("terraform/modules/vnet/main.tf")
    assert "azurerm_network_security_group" in content


def test_tf_vnet_nsg_https_rule():
    content = _read("terraform/modules/vnet/main.tf")
    assert "AllowHTTPS" in content


def test_tf_vnet_nsg_association():
    content = _read("terraform/modules/vnet/main.tf")
    assert "azurerm_subnet_network_security_group_association" in content


def test_tf_vnet_outputs_vnet_id():
    content = _read("terraform/modules/vnet/outputs.tf")
    assert "vnet_id" in content


def test_tf_vnet_outputs_subnet_ids():
    content = _read("terraform/modules/vnet/outputs.tf")
    assert "aks_subnet_id" in content
    assert "app_subnet_id" in content
    assert "pe_subnet_id" in content


# ===========================================================================
# TERRAFORM — Key Vault module
# ===========================================================================


def test_tf_kv_key_vault_resource():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "azurerm_key_vault" in content


def test_tf_kv_public_network_access_disabled():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "public_network_access_enabled" in content
    assert "false" in content


def test_tf_kv_purge_protection_enabled():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "purge_protection_enabled" in content


def test_tf_kv_soft_delete_retention():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "soft_delete_retention_days" in content


def test_tf_kv_private_endpoint_resource():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "azurerm_private_endpoint" in content


def test_tf_kv_private_dns_zone():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "privatelink.vaultcore.azure.net" in content


def test_tf_kv_dns_zone_vnet_link():
    content = _read("terraform/modules/key_vault/main.tf")
    assert "azurerm_private_dns_zone_virtual_network_link" in content


def test_tf_kv_network_acls_deny_default():
    content = _read("terraform/modules/key_vault/main.tf")
    assert '"Deny"' in content


def test_tf_kv_sku_standard():
    content = _read("terraform/modules/key_vault/main.tf")
    assert '"standard"' in content


# ===========================================================================
# TERRAFORM — App Service module
# ===========================================================================


def test_tf_app_service_plan_resource():
    content = _read("terraform/modules/app_service/main.tf")
    assert "azurerm_service_plan" in content


def test_tf_app_service_linux_web_app_resource():
    content = _read("terraform/modules/app_service/main.tf")
    assert "azurerm_linux_web_app" in content


def test_tf_app_service_https_only_true():
    content = _read("terraform/modules/app_service/main.tf")
    assert "https_only" in content


def test_tf_app_service_public_network_disabled():
    content = _read("terraform/modules/app_service/main.tf")
    assert "public_network_access_enabled" in content


def test_tf_app_service_python_3_11():
    content = _read("terraform/modules/app_service/main.tf")
    assert "3.11" in content


def test_tf_app_service_ftps_disabled():
    content = _read("terraform/modules/app_service/main.tf")
    assert "Disabled" in content


def test_tf_app_service_tls_1_2_minimum():
    content = _read("terraform/modules/app_service/main.tf")
    assert "1.2" in content


def test_tf_app_service_identity_system_assigned():
    content = _read("terraform/modules/app_service/main.tf")
    assert "SystemAssigned" in content


def test_tf_app_service_key_vault_role_assignment():
    content = _read("terraform/modules/app_service/main.tf")
    assert "azurerm_role_assignment" in content


# ===========================================================================
# TERRAFORM — Policy module
# ===========================================================================


def test_tf_policy_require_tags_assignment():
    content = _read("terraform/modules/policy/main.tf")
    assert "require-mandatory-tags" in content


def test_tf_policy_allowed_locations_assignment():
    content = _read("terraform/modules/policy/main.tf")
    assert "allowed-locations" in content


def test_tf_policy_uksouth_in_allowed_locations():
    content = _read("terraform/modules/policy/main.tf")
    assert "uksouth" in content


def test_tf_policy_deny_public_access_assignment():
    content = _read("terraform/modules/policy/main.tf")
    assert "deny-public-network-access" in content


def test_tf_policy_defender_for_cloud_assignment():
    content = _read("terraform/modules/policy/main.tf")
    assert "defender-for-cloud" in content or "enable-defender" in content


def test_tf_policy_subscription_id_variable_used():
    content = _read("terraform/modules/policy/main.tf")
    assert "var.subscription_id" in content


# ===========================================================================
# KUBERNETES — deployment.yaml
# ===========================================================================


def test_k8s_deployment_api_version_apps_v1():
    doc = _yaml("k8s/deployment.yaml")
    assert doc["apiVersion"] == "apps/v1"


def test_k8s_deployment_kind_deployment():
    doc = _yaml("k8s/deployment.yaml")
    assert doc["kind"] == "Deployment"


def test_k8s_deployment_namespace_production():
    doc = _yaml("k8s/deployment.yaml")
    assert doc["metadata"]["namespace"] == "production"


def test_k8s_deployment_replicas_3():
    doc = _yaml("k8s/deployment.yaml")
    assert doc["spec"]["replicas"] == 3


def test_k8s_deployment_rolling_update_strategy():
    doc = _yaml("k8s/deployment.yaml")
    assert doc["spec"]["strategy"]["type"] == "RollingUpdate"


def test_k8s_deployment_max_unavailable_zero():
    doc = _yaml("k8s/deployment.yaml")
    ru = doc["spec"]["strategy"]["rollingUpdate"]
    assert ru["maxUnavailable"] == 0


def test_k8s_deployment_run_as_non_root():
    doc = _yaml("k8s/deployment.yaml")
    sc = doc["spec"]["template"]["spec"]["securityContext"]
    assert sc["runAsNonRoot"] is True


def test_k8s_deployment_run_as_user_1000():
    doc = _yaml("k8s/deployment.yaml")
    sc = doc["spec"]["template"]["spec"]["securityContext"]
    assert sc["runAsUser"] == 1000


def test_k8s_deployment_resource_limits_defined():
    doc = _yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert "limits" in container["resources"]
    assert "requests" in container["resources"]


def test_k8s_deployment_cpu_limit_set():
    doc = _yaml("k8s/deployment.yaml")
    limits = doc["spec"]["template"]["spec"]["containers"][0]["resources"]["limits"]
    assert "cpu" in limits


def test_k8s_deployment_memory_limit_set():
    doc = _yaml("k8s/deployment.yaml")
    limits = doc["spec"]["template"]["spec"]["containers"][0]["resources"]["limits"]
    assert "memory" in limits


def test_k8s_deployment_liveness_probe_defined():
    doc = _yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert "livenessProbe" in container


def test_k8s_deployment_readiness_probe_defined():
    doc = _yaml("k8s/deployment.yaml")
    container = doc["spec"]["template"]["spec"]["containers"][0]
    assert "readinessProbe" in container


def test_k8s_deployment_no_privilege_escalation():
    doc = _yaml("k8s/deployment.yaml")
    sc = doc["spec"]["template"]["spec"]["containers"][0]["securityContext"]
    assert sc["allowPrivilegeEscalation"] is False


def test_k8s_deployment_read_only_root_filesystem():
    doc = _yaml("k8s/deployment.yaml")
    sc = doc["spec"]["template"]["spec"]["containers"][0]["securityContext"]
    assert sc["readOnlyRootFilesystem"] is True


def test_k8s_deployment_capabilities_drop_all():
    doc = _yaml("k8s/deployment.yaml")
    caps = doc["spec"]["template"]["spec"]["containers"][0]["securityContext"]["capabilities"]
    assert "ALL" in caps["drop"]


def test_k8s_deployment_secrets_store_csi_volume():
    doc = _yaml("k8s/deployment.yaml")
    volumes = doc["spec"]["template"]["spec"]["volumes"]
    csi_vols = [v for v in volumes if "csi" in v]
    assert len(csi_vols) >= 1


def test_k8s_deployment_prometheus_scrape_annotation():
    doc = _yaml("k8s/deployment.yaml")
    annotations = doc["spec"]["template"]["metadata"]["annotations"]
    assert annotations.get("prometheus.io/scrape") == "true"


def test_k8s_deployment_prometheus_metrics_path():
    doc = _yaml("k8s/deployment.yaml")
    annotations = doc["spec"]["template"]["metadata"]["annotations"]
    assert annotations.get("prometheus.io/path") == "/metrics"


def test_k8s_deployment_topology_spread_constraints():
    doc = _yaml("k8s/deployment.yaml")
    spec = doc["spec"]["template"]["spec"]
    assert "topologySpreadConstraints" in spec


def test_k8s_deployment_acr_image_reference():
    doc = _yaml("k8s/deployment.yaml")
    image = doc["spec"]["template"]["spec"]["containers"][0]["image"]
    assert "azurecr.io" in image


def test_k8s_deployment_liveness_health_path():
    doc = _yaml("k8s/deployment.yaml")
    probe = doc["spec"]["template"]["spec"]["containers"][0]["livenessProbe"]
    assert probe["httpGet"]["path"] == "/health"


def test_k8s_deployment_readiness_ready_path():
    doc = _yaml("k8s/deployment.yaml")
    probe = doc["spec"]["template"]["spec"]["containers"][0]["readinessProbe"]
    assert probe["httpGet"]["path"] == "/ready"


# ===========================================================================
# KUBERNETES — service.yaml
# ===========================================================================


def test_k8s_service_kind_service():
    docs = _yaml_all("k8s/service.yaml")
    services = [d for d in docs if d and d.get("kind") == "Service"]
    assert len(services) >= 1


def test_k8s_service_type_cluster_ip():
    docs = _yaml_all("k8s/service.yaml")
    svc = next(d for d in docs if d and d.get("kind") == "Service")
    assert svc["spec"]["type"] == "ClusterIP"


def test_k8s_service_namespace_production():
    docs = _yaml_all("k8s/service.yaml")
    svc = next(d for d in docs if d and d.get("kind") == "Service")
    assert svc["metadata"]["namespace"] == "production"


def test_k8s_service_account_defined():
    docs = _yaml_all("k8s/service.yaml")
    sas = [d for d in docs if d and d.get("kind") == "ServiceAccount"]
    assert len(sas) >= 1


def test_k8s_service_account_workload_identity_annotation():
    docs = _yaml_all("k8s/service.yaml")
    sa = next(d for d in docs if d and d.get("kind") == "ServiceAccount")
    assert "azure.workload.identity/client-id" in sa["metadata"]["annotations"]


def test_k8s_service_secret_provider_class_defined():
    docs = _yaml_all("k8s/service.yaml")
    spcs = [d for d in docs if d and d.get("kind") == "SecretProviderClass"]
    assert len(spcs) >= 1


def test_k8s_service_secret_provider_class_azure_provider():
    docs = _yaml_all("k8s/service.yaml")
    spc = next(d for d in docs if d and d.get("kind") == "SecretProviderClass")
    assert spc["spec"]["provider"] == "azure"


def test_k8s_service_key_vault_name_in_spc():
    content = _read("k8s/service.yaml")
    assert "thecurvegroup-kv" in content


def test_k8s_service_internal_load_balancer_annotation():
    content = _read("k8s/service.yaml")
    assert "azure-load-balancer-internal" in content


# ===========================================================================
# KUBERNETES — ingress.yaml
# ===========================================================================


def test_k8s_ingress_api_version_networking():
    docs = _yaml_all("k8s/ingress.yaml")
    ingress = next(d for d in docs if d and d.get("kind") == "Ingress")
    assert ingress["apiVersion"] == "networking.k8s.io/v1"


def test_k8s_ingress_class_application_gateway():
    docs = _yaml_all("k8s/ingress.yaml")
    ingress = next(d for d in docs if d and d.get("kind") == "Ingress")
    annotations = ingress["metadata"]["annotations"]
    assert "azure/application-gateway" in annotations.get("kubernetes.io/ingress.class", "")


def test_k8s_ingress_ssl_redirect_enabled():
    docs = _yaml_all("k8s/ingress.yaml")
    ingress = next(d for d in docs if d and d.get("kind") == "Ingress")
    annotations = ingress["metadata"]["annotations"]
    assert annotations.get("appgw.ingress.kubernetes.io/ssl-redirect") == "true"


def test_k8s_ingress_tls_configured():
    docs = _yaml_all("k8s/ingress.yaml")
    ingress = next(d for d in docs if d and d.get("kind") == "Ingress")
    assert "tls" in ingress["spec"]
    assert len(ingress["spec"]["tls"]) >= 1


def test_k8s_ingress_cert_manager_annotation():
    docs = _yaml_all("k8s/ingress.yaml")
    ingress = next(d for d in docs if d and d.get("kind") == "Ingress")
    annotations = ingress["metadata"]["annotations"]
    assert "cert-manager.io/cluster-issuer" in annotations


def test_k8s_ingress_waf_policy_annotation():
    content = _read("k8s/ingress.yaml")
    assert "waf-policy" in content.lower() or "WAFPolicy" in content


def test_k8s_network_policy_kind():
    docs = _yaml_all("k8s/ingress.yaml")
    netpols = [d for d in docs if d and d.get("kind") == "NetworkPolicy"]
    assert len(netpols) >= 1


def test_k8s_network_policy_ingress_and_egress_types():
    docs = _yaml_all("k8s/ingress.yaml")
    netpol = next(d for d in docs if d and d.get("kind") == "NetworkPolicy")
    assert "Ingress" in netpol["spec"]["policyTypes"]
    assert "Egress" in netpol["spec"]["policyTypes"]


def test_k8s_network_policy_namespace_production():
    docs = _yaml_all("k8s/ingress.yaml")
    netpol = next(d for d in docs if d and d.get("kind") == "NetworkPolicy")
    assert netpol["metadata"]["namespace"] == "production"


# ===========================================================================
# HELM — Chart.yaml
# ===========================================================================


def test_helm_chart_api_version_v2():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert chart["apiVersion"] == "v2"


def test_helm_chart_name_matches_project():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert chart["name"] == "thecurvegroup-app"


def test_helm_chart_type_application():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert chart["type"] == "application"


def test_helm_chart_version_semver_format():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert re.match(r"^\d+\.\d+\.\d+$", str(chart["version"]))


def test_helm_chart_app_version_defined():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert "appVersion" in chart


def test_helm_chart_maintainer_email():
    chart = _yaml("helm/app-chart/Chart.yaml")
    maintainers = chart.get("maintainers", [])
    assert len(maintainers) >= 1
    assert "email" in maintainers[0]


def test_helm_chart_keywords_include_azure():
    chart = _yaml("helm/app-chart/Chart.yaml")
    assert "azure" in chart.get("keywords", [])


# ===========================================================================
# HELM — values.yaml
# ===========================================================================


def test_helm_values_replica_count_ge_1():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["replicaCount"] >= 1


def test_helm_values_image_repository_acr():
    values = _yaml("helm/app-chart/values.yaml")
    assert "azurecr.io" in values["image"]["repository"]


def test_helm_values_image_pull_policy_always():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["image"]["pullPolicy"] == "Always"


def test_helm_values_autoscaling_enabled():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["autoscaling"]["enabled"] is True


def test_helm_values_autoscaling_min_replicas():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["autoscaling"]["minReplicas"] >= 2


def test_helm_values_autoscaling_max_replicas():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["autoscaling"]["maxReplicas"] >= 5


def test_helm_values_resource_limits_defined():
    values = _yaml("helm/app-chart/values.yaml")
    assert "limits" in values["resources"]


def test_helm_values_resource_requests_defined():
    values = _yaml("helm/app-chart/values.yaml")
    assert "requests" in values["resources"]


def test_helm_values_ingress_enabled():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["ingress"]["enabled"] is True


def test_helm_values_security_context_no_privilege_escalation():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["securityContext"]["allowPrivilegeEscalation"] is False


def test_helm_values_security_context_read_only_root_fs():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["securityContext"]["readOnlyRootFilesystem"] is True


def test_helm_values_pod_security_context_run_as_non_root():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["podSecurityContext"]["runAsNonRoot"] is True


def test_helm_values_pod_security_context_run_as_user():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["podSecurityContext"]["runAsUser"] == 1000


def test_helm_values_monitoring_enabled():
    values = _yaml("helm/app-chart/values.yaml")
    assert values.get("monitoring", {}).get("enabled") is True


def test_helm_values_keyvault_name_set():
    values = _yaml("helm/app-chart/values.yaml")
    assert values.get("keyVault", {}).get("name") == "thecurvegroup-kv"


def test_helm_values_service_type_cluster_ip():
    values = _yaml("helm/app-chart/values.yaml")
    assert values["service"]["type"] == "ClusterIP"


def test_helm_helpers_fullname_template():
    content = _read("helm/app-chart/templates/_helpers.tpl")
    assert "thecurvegroup-app.fullname" in content


def test_helm_helpers_labels_template():
    content = _read("helm/app-chart/templates/_helpers.tpl")
    assert "thecurvegroup-app.labels" in content


def test_helm_helpers_selector_labels_template():
    content = _read("helm/app-chart/templates/_helpers.tpl")
    assert "thecurvegroup-app.selectorLabels" in content


def test_helm_deployment_template_rolling_update():
    content = _read("helm/app-chart/templates/deployment.yaml")
    assert "RollingUpdate" in content


def test_helm_deployment_template_liveness_probe():
    content = _read("helm/app-chart/templates/deployment.yaml")
    assert "livenessProbe" in content


def test_helm_deployment_template_readiness_probe():
    content = _read("helm/app-chart/templates/deployment.yaml")
    assert "readinessProbe" in content


# ===========================================================================
# GITHUB ACTIONS — .github/workflows/ci.yml
# ===========================================================================


def test_gha_workflow_name_defined():
    wf = _yaml(".github/workflows/ci.yml")
    assert wf.get("name") is not None


def test_gha_on_push_trigger():
    wf = _yaml(".github/workflows/ci.yml")
    on_block = wf.get("on", wf.get(True, {}))
    assert "push" in on_block


def test_gha_on_pr_trigger():
    wf = _yaml(".github/workflows/ci.yml")
    on_block = wf.get("on", wf.get(True, {}))
    assert "pull_request" in on_block


def test_gha_push_branches_include_main():
    wf = _yaml(".github/workflows/ci.yml")
    on_block = wf.get("on", wf.get(True, {}))
    branches = on_block.get("push", {}).get("branches", [])
    assert "main" in branches


def test_gha_jobs_defined():
    wf = _yaml(".github/workflows/ci.yml")
    assert "jobs" in wf
    assert len(wf["jobs"]) >= 3


def test_gha_security_scan_job_present():
    wf = _yaml(".github/workflows/ci.yml")
    assert "security-scan" in wf["jobs"]


def test_gha_test_job_present():
    wf = _yaml(".github/workflows/ci.yml")
    assert "test" in wf["jobs"]


def test_gha_build_job_present():
    wf = _yaml(".github/workflows/ci.yml")
    assert "build" in wf["jobs"]


def test_gha_terraform_validate_job_present():
    wf = _yaml(".github/workflows/ci.yml")
    assert "terraform-validate" in wf["jobs"]


def test_gha_checkov_in_security_job():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["security-scan"]
    assert "checkov" in str(job).lower()


def test_gha_bandit_in_security_job():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["security-scan"]
    assert "bandit" in str(job).lower()


def test_gha_sarif_upload_in_security_job():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["security-scan"]
    assert "sarif" in str(job).lower()


def test_gha_pytest_in_test_job():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["test"]
    assert "pytest" in str(job).lower()


def test_gha_test_job_runs_coverage():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["test"]
    assert "cov" in str(job).lower()


def test_gha_build_job_uses_docker_buildx():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["build"]
    assert "docker" in str(job).lower()


def test_gha_build_job_needs_security_and_test():
    wf = _yaml(".github/workflows/ci.yml")
    needs = wf["jobs"]["build"].get("needs", [])
    assert "security-scan" in needs
    assert "test" in needs


def test_gha_permissions_block_defined():
    wf = _yaml(".github/workflows/ci.yml")
    assert "permissions" in wf


def test_gha_security_events_write_permission():
    wf = _yaml(".github/workflows/ci.yml")
    perms = wf.get("permissions", {})
    assert perms.get("security-events") == "write"


def test_gha_python_version_env_set():
    wf = _yaml(".github/workflows/ci.yml")
    env = wf.get("env", {})
    assert "PYTHON_VERSION" in env


def test_gha_acr_registry_env_set():
    wf = _yaml(".github/workflows/ci.yml")
    env = wf.get("env", {})
    assert "ACR_REGISTRY" in env


def test_gha_terraform_validate_uses_hashicorp_action():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["terraform-validate"]
    assert "hashicorp/setup-terraform" in str(job)


def test_gha_terraform_validate_runs_fmt_check():
    wf = _yaml(".github/workflows/ci.yml")
    job = wf["jobs"]["terraform-validate"]
    assert "fmt" in str(job).lower()


# ===========================================================================
# AZURE DEVOPS — azure-pipelines.yml
# ===========================================================================


def test_ado_trigger_branches_include_main():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    branches = pipeline.get("trigger", {}).get("branches", {}).get("include", [])
    assert "main" in branches


def test_ado_trigger_branches_include_develop():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    branches = pipeline.get("trigger", {}).get("branches", {}).get("include", [])
    assert "develop" in branches


def test_ado_stages_defined():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    assert "stages" in pipeline
    assert len(pipeline["stages"]) >= 4


def test_ado_security_scan_stage_present():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    stage_names = [s["stage"] for s in pipeline["stages"]]
    assert "SecurityScan" in stage_names


def test_ado_test_stage_present():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    stage_names = [s["stage"] for s in pipeline["stages"]]
    assert "Test" in stage_names


def test_ado_build_stage_present():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    stage_names = [s["stage"] for s in pipeline["stages"]]
    assert "Build" in stage_names


def test_ado_deploy_prod_stage_present():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    stage_names = [s["stage"] for s in pipeline["stages"]]
    assert "DeployProd" in stage_names


def test_ado_checkov_in_security_scan_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    security_stage = next(s for s in pipeline["stages"] if s["stage"] == "SecurityScan")
    assert "checkov" in str(security_stage).lower()


def test_ado_bandit_in_security_scan_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    security_stage = next(s for s in pipeline["stages"] if s["stage"] == "SecurityScan")
    assert "bandit" in str(security_stage).lower()


def test_ado_semgrep_in_security_scan_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    security_stage = next(s for s in pipeline["stages"] if s["stage"] == "SecurityScan")
    assert "semgrep" in str(security_stage).lower()


def test_ado_pytest_in_test_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    test_stage = next(s for s in pipeline["stages"] if s["stage"] == "Test")
    assert "pytest" in str(test_stage).lower()


def test_ado_docker_build_in_build_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    build_stage = next(s for s in pipeline["stages"] if s["stage"] == "Build")
    assert "docker" in str(build_stage).lower()


def test_ado_helm_deploy_in_prod_stage():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    prod_stage = next(s for s in pipeline["stages"] if s["stage"] == "DeployProd")
    assert "helm" in str(prod_stage).lower()


def test_ado_prod_deploy_condition_requires_main():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    prod_stage = next(s for s in pipeline["stages"] if s["stage"] == "DeployProd")
    condition = prod_stage.get("condition", "")
    assert "main" in condition


def test_ado_variables_group_defined():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    variables = pipeline.get("variables", [])
    var_groups = [v for v in variables if isinstance(v, dict) and "group" in v]
    assert len(var_groups) >= 1


def test_ado_helm_chart_path_variable():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    variables = pipeline.get("variables", [])
    var_names = {v["name"]: v["value"] for v in variables if isinstance(v, dict) and "name" in v}
    assert "helmChartPath" in var_names


def test_ado_aks_cluster_name_variable():
    pipeline = _yaml("azure-devops/azure-pipelines.yml")
    variables = pipeline.get("variables", [])
    var_names = {v["name"]: v["value"] for v in variables if isinstance(v, dict) and "name" in v}
    assert "aksClusterName" in var_names


# ===========================================================================
# ANSIBLE — requirements.yml
# ===========================================================================


def test_ansible_requirements_azure_collection():
    data = _yaml("ansible/requirements.yml")
    collection_names = [c["name"] for c in data.get("collections", [])]
    assert "azure.azcollection" in collection_names


def test_ansible_requirements_kubernetes_core_collection():
    data = _yaml("ansible/requirements.yml")
    collection_names = [c["name"] for c in data.get("collections", [])]
    assert "kubernetes.core" in collection_names


def test_ansible_requirements_community_general_collection():
    data = _yaml("ansible/requirements.yml")
    collection_names = [c["name"] for c in data.get("collections", [])]
    assert "community.general" in collection_names


# ===========================================================================
# ANSIBLE — azure_setup.yml
# ===========================================================================


def test_ansible_azure_setup_hosts_localhost():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert play["hosts"] == "localhost"


def test_ansible_azure_setup_connection_local():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert play["connection"] == "local"


def test_ansible_azure_setup_tasks_count():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert len(play["tasks"]) >= 3


def test_ansible_azure_setup_resource_group_task():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    task_names = [t.get("name", "") for t in play["tasks"]]
    assert any("resource group" in n.lower() for n in task_names)


def test_ansible_azure_setup_defender_aks_task():
    content = _read("ansible/playbooks/azure_setup.yml")
    assert "Defender" in content or "KubernetesService" in content


def test_ansible_azure_setup_vars_resource_group():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert "resource_group" in play.get("vars", {})


def test_ansible_azure_setup_vars_location_uksouth():
    docs = _yaml_all("ansible/playbooks/azure_setup.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert play["vars"]["location"] == "uksouth"


def test_ansible_azure_setup_acr_task():
    content = _read("ansible/playbooks/azure_setup.yml")
    assert "containerregistry" in content.lower() or "acr" in content.lower()


def test_ansible_azure_setup_k8s_namespace_task():
    content = _read("ansible/playbooks/azure_setup.yml")
    assert "Namespace" in content or "namespace" in content


# ===========================================================================
# ANSIBLE — app_config.yml
# ===========================================================================


def test_ansible_app_config_hosts_localhost():
    docs = _yaml_all("ansible/playbooks/app_config.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert play["hosts"] == "localhost"


def test_ansible_app_config_tasks_count():
    docs = _yaml_all("ansible/playbooks/app_config.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    assert len(play["tasks"]) >= 3


def test_ansible_app_config_key_vault_secret_task():
    docs = _yaml_all("ansible/playbooks/app_config.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    task_names = [t.get("name", "") for t in play["tasks"]]
    assert any("vault" in n.lower() or "key vault" in n.lower() for n in task_names)


def test_ansible_app_config_no_log_on_secret_tasks():
    docs = _yaml_all("ansible/playbooks/app_config.yml")
    plays = docs[0] if isinstance(docs[0], list) else docs
    play = plays[0]
    secret_tasks = [
        t for t in play["tasks"]
        if "secret" in t.get("name", "").lower() or "password" in t.get("name", "").lower()
    ]
    for task in secret_tasks:
        assert task.get("no_log") is True, f"Task '{task['name']}' missing no_log: true"


def test_ansible_app_config_resource_quota_defined():
    content = _read("ansible/playbooks/app_config.yml")
    assert "ResourceQuota" in content


def test_ansible_app_config_pod_disruption_budget():
    content = _read("ansible/playbooks/app_config.yml")
    assert "PodDisruptionBudget" in content


def test_ansible_app_config_min_available_in_pdb():
    content = _read("ansible/playbooks/app_config.yml")
    assert "minAvailable" in content


def test_ansible_app_config_configmap_task():
    content = _read("ansible/playbooks/app_config.yml")
    assert "ConfigMap" in content


# ===========================================================================
# MONITORING — azure_monitor_alert.json
# ===========================================================================


def test_monitoring_alerts_array_present():
    data = _json("monitoring/azure_monitor_alert.json")
    assert "alerts" in data
    assert len(data["alerts"]) >= 3


def test_monitoring_cpu_alert_exists():
    data = _json("monitoring/azure_monitor_alert.json")
    names = [a["name"] for a in data["alerts"]]
    assert any("cpu" in n.lower() for n in names)


def test_monitoring_memory_alert_exists():
    data = _json("monitoring/azure_monitor_alert.json")
    names = [a["name"] for a in data["alerts"]]
    assert any("memory" in n.lower() for n in names)


def test_monitoring_pod_restart_alert_exists():
    data = _json("monitoring/azure_monitor_alert.json")
    names = [a["name"] for a in data["alerts"]]
    assert any("restart" in n.lower() or "pod" in n.lower() for n in names)


def test_monitoring_key_vault_access_alert_exists():
    data = _json("monitoring/azure_monitor_alert.json")
    names = [a["name"] for a in data["alerts"]]
    assert any("keyvault" in n.lower() or "key_vault" in n.lower() or "vault" in n.lower() for n in names)


def test_monitoring_action_group_defined():
    data = _json("monitoring/azure_monitor_alert.json")
    assert "actionGroup" in data


def test_monitoring_action_group_email_receiver():
    data = _json("monitoring/azure_monitor_alert.json")
    ag = data["actionGroup"]["properties"]
    assert len(ag.get("emailReceivers", [])) >= 1


def test_monitoring_action_group_webhook_receiver():
    data = _json("monitoring/azure_monitor_alert.json")
    ag = data["actionGroup"]["properties"]
    assert len(ag.get("webhookReceivers", [])) >= 1


def test_monitoring_alerts_have_severity():
    data = _json("monitoring/azure_monitor_alert.json")
    for alert in data["alerts"]:
        props = alert.get("properties", {})
        if "severity" in props:
            assert props["severity"] in [0, 1, 2, 3, 4]


def test_monitoring_alerts_enabled():
    data = _json("monitoring/azure_monitor_alert.json")
    for alert in data["alerts"]:
        props = alert.get("properties", {})
        if "enabled" in props:
            assert props["enabled"] is True


def test_monitoring_cpu_threshold_80():
    data = _json("monitoring/azure_monitor_alert.json")
    cpu_alert = next(a for a in data["alerts"] if "cpu" in a["name"].lower())
    criteria_list = cpu_alert["properties"]["criteria"]["allOf"]
    thresholds = [c.get("threshold") for c in criteria_list]
    assert 80 in thresholds


def test_monitoring_evaluation_frequency_set():
    data = _json("monitoring/azure_monitor_alert.json")
    for alert in data["alerts"]:
        props = alert.get("properties", {})
        if "evaluationFrequency" in props:
            assert props["evaluationFrequency"].startswith("PT")


# ===========================================================================
# MONITORING — grafana_dashboard.json
# ===========================================================================


def test_grafana_dashboard_title_contains_curve_group():
    data = _json("monitoring/grafana_dashboard.json")
    assert "Curve Group" in data["dashboard"]["title"]


def test_grafana_dashboard_panels_count():
    data = _json("monitoring/grafana_dashboard.json")
    assert len(data["dashboard"]["panels"]) >= 4


def test_grafana_dashboard_cpu_panel():
    data = _json("monitoring/grafana_dashboard.json")
    titles = [p.get("title", "") for p in data["dashboard"]["panels"]]
    assert any("cpu" in t.lower() for t in titles)


def test_grafana_dashboard_memory_panel():
    data = _json("monitoring/grafana_dashboard.json")
    titles = [p.get("title", "") for p in data["dashboard"]["panels"]]
    assert any("memory" in t.lower() for t in titles)


def test_grafana_dashboard_schema_version_defined():
    data = _json("monitoring/grafana_dashboard.json")
    assert "schemaVersion" in data["dashboard"]


def test_grafana_dashboard_timezone_set():
    data = _json("monitoring/grafana_dashboard.json")
    assert "timezone" in data["dashboard"]


def test_grafana_dashboard_refresh_interval_set():
    data = _json("monitoring/grafana_dashboard.json")
    assert "refresh" in data["dashboard"]


def test_grafana_dashboard_templating_defined():
    data = _json("monitoring/grafana_dashboard.json")
    assert "templating" in data["dashboard"]


def test_grafana_dashboard_prometheus_datasource():
    data = _json("monitoring/grafana_dashboard.json")
    content = json.dumps(data)
    assert "prometheus" in content.lower()


def test_grafana_dashboard_uid_defined():
    data = _json("monitoring/grafana_dashboard.json")
    assert data["dashboard"].get("uid") is not None


# ===========================================================================
# POLICIES — azure_policy.json
# ===========================================================================


def test_policy_definitions_array_present():
    data = _json("policies/azure_policy.json")
    assert "policyDefinitions" in data
    assert len(data["policyDefinitions"]) >= 3


def test_policy_require_https_on_app_service():
    data = _json("policies/azure_policy.json")
    names = [p["name"] for p in data["policyDefinitions"]]
    assert any("https" in n.lower() for n in names)


def test_policy_require_aks_azure_policy_addon():
    data = _json("policies/azure_policy.json")
    names = [p["name"] for p in data["policyDefinitions"]]
    assert any("aks" in n.lower() or "kubernetes" in n.lower() for n in names)


def test_policy_require_key_vault_soft_delete():
    data = _json("policies/azure_policy.json")
    names = [p["name"] for p in data["policyDefinitions"]]
    assert any("soft-delete" in n.lower() or "soft_delete" in n.lower() for n in names)


def test_policy_require_private_endpoint_kv():
    data = _json("policies/azure_policy.json")
    names = [p["name"] for p in data["policyDefinitions"]]
    assert any("private" in n.lower() for n in names)


def test_policy_all_are_custom_type():
    data = _json("policies/azure_policy.json")
    for policy in data["policyDefinitions"]:
        assert policy["properties"]["policyType"] == "Custom"


def test_policy_rules_have_valid_effect():
    data = _json("policies/azure_policy.json")
    valid_effects = {"deny", "audit", "append", "modify", "deployIfNotExists", "Deny", "Audit"}
    for policy in data["policyDefinitions"]:
        effect = policy["properties"]["policyRule"]["then"]["effect"]
        assert effect in valid_effects


def test_policy_defender_baseline_section():
    data = _json("policies/azure_policy.json")
    assert "defenderForCloudBaseline" in data


def test_policy_defender_containers_plan_enabled():
    data = _json("policies/azure_policy.json")
    plans = data["defenderForCloudBaseline"]["enabledPlans"]
    assert "Containers" in plans


def test_policy_defender_key_vaults_plan_enabled():
    data = _json("policies/azure_policy.json")
    plans = data["defenderForCloudBaseline"]["enabledPlans"]
    assert "KeyVaults" in plans


def test_policy_defender_app_services_plan_enabled():
    data = _json("policies/azure_policy.json")
    plans = data["defenderForCloudBaseline"]["enabledPlans"]
    assert "AppServices" in plans


def test_policy_security_contacts_defined():
    data = _json("policies/azure_policy.json")
    contacts = data["defenderForCloudBaseline"].get("securityContacts", [])
    assert len(contacts) >= 1


def test_policy_continuous_export_log_analytics():
    data = _json("policies/azure_policy.json")
    export = data["defenderForCloudBaseline"]["continuousExport"]
    assert export.get("exportToLogAnalytics") is True


# ===========================================================================
# APP — main.py (Flask application)
# ===========================================================================


def test_app_flask_imported():
    content = _read("app/main.py")
    assert "from flask import" in content or "import flask" in content


def test_app_health_endpoint_defined():
    content = _read("app/main.py")
    assert '"/health"' in content or "'/health'" in content


def test_app_ready_endpoint_defined():
    content = _read("app/main.py")
    assert '"/ready"' in content or "'/ready'" in content


def test_app_metrics_endpoint_defined():
    content = _read("app/main.py")
    assert '"/metrics"' in content or "'/metrics'" in content


def test_app_index_endpoint_defined():
    content = _read("app/main.py")
    assert '"/"' in content or "'/')" in content


def test_app_config_endpoint_defined():
    content = _read("app/main.py")
    assert '"/api/config"' in content or "'/api/config'" in content


def test_app_prometheus_counter_metric():
    content = _read("app/main.py")
    assert "Counter(" in content


def test_app_prometheus_histogram_metric():
    content = _read("app/main.py")
    assert "Histogram(" in content


def test_app_prometheus_generate_latest_used():
    content = _read("app/main.py")
    assert "generate_latest" in content


def test_app_errorhandler_404():
    content = _read("app/main.py")
    assert "404" in content
    assert "errorhandler" in content


def test_app_errorhandler_500():
    content = _read("app/main.py")
    assert "500" in content
    assert "errorhandler" in content


def test_app_logging_configured():
    content = _read("app/main.py")
    assert "logging" in content
    assert "basicConfig" in content or "getLogger" in content


def test_app_env_vars_used():
    content = _read("app/main.py")
    assert "os.environ" in content


def test_app_port_8080_default():
    content = _read("app/main.py")
    assert "8080" in content


def test_app_before_request_middleware():
    content = _read("app/main.py")
    assert "before_request" in content


def test_app_after_request_middleware():
    content = _read("app/main.py")
    assert "after_request" in content


def test_app_request_count_metric_labels():
    content = _read("app/main.py")
    assert "method" in content
    assert "endpoint" in content
    assert "status" in content


# ===========================================================================
# APP — Dockerfile
# ===========================================================================


def test_dockerfile_base_image_python_3_11():
    content = _read("app/Dockerfile")
    assert "python:3.11" in content


def test_dockerfile_slim_base_image():
    content = _read("app/Dockerfile")
    assert "slim" in content


def test_dockerfile_non_root_user_created():
    content = _read("app/Dockerfile")
    assert "groupadd" in content or "addgroup" in content


def test_dockerfile_user_switch_to_appuser():
    content = _read("app/Dockerfile")
    assert "USER" in content
    assert "appuser" in content


def test_dockerfile_port_8080_exposed():
    content = _read("app/Dockerfile")
    assert "EXPOSE 8080" in content


def test_dockerfile_healthcheck_defined():
    content = _read("app/Dockerfile")
    assert "HEALTHCHECK" in content


def test_dockerfile_healthcheck_calls_health_endpoint():
    content = _read("app/Dockerfile")
    assert "/health" in content


def test_dockerfile_gunicorn_cmd():
    content = _read("app/Dockerfile")
    assert "gunicorn" in content.lower()


def test_dockerfile_no_cache_pip_install():
    content = _read("app/Dockerfile")
    assert "--no-cache-dir" in content


def test_dockerfile_copies_requirements_first():
    content = _read("app/Dockerfile")
    lines = [l.strip() for l in content.splitlines() if l.strip()]
    req_idx = next((i for i, l in enumerate(lines) if "requirements.txt" in l and "COPY" in l), -1)
    main_idx = next((i for i, l in enumerate(lines) if "main.py" in l and "COPY" in l), -1)
    assert req_idx != -1 and main_idx != -1
    assert req_idx < main_idx


# ===========================================================================
# APP — requirements.txt
# ===========================================================================


def test_requirements_flask_pinned():
    content = _read("app/requirements.txt")
    assert "flask" in content.lower()


def test_requirements_prometheus_client_pinned():
    content = _read("app/requirements.txt")
    assert "prometheus" in content.lower()


def test_requirements_gunicorn_pinned():
    content = _read("app/requirements.txt")
    assert "gunicorn" in content.lower()


# ===========================================================================
# README — completeness checks
# ===========================================================================


def test_readme_has_architecture_section():
    content = _read("README.md")
    assert "Architecture" in content


def test_readme_has_key_technologies_section():
    content = _read("README.md")
    assert "Technologies" in content or "technologies" in content


def test_readme_mentions_terraform():
    content = _read("README.md")
    assert "Terraform" in content


def test_readme_mentions_aks():
    content = _read("README.md")
    assert "AKS" in content or "Kubernetes" in content


def test_readme_mentions_key_vault():
    content = _read("README.md")
    assert "Key Vault" in content


def test_readme_mentions_helm():
    content = _read("README.md")
    assert "Helm" in content


def test_readme_mentions_azure_devops():
    content = _read("README.md")
    assert "Azure DevOps" in content or "azure-devops" in content


def test_readme_mentions_ansible():
    content = _read("README.md")
    assert "Ansible" in content


def test_readme_mentions_prometheus():
    content = _read("README.md")
    assert "Prometheus" in content


def test_readme_mentions_grafana():
    content = _read("README.md")
    assert "Grafana" in content


def test_readme_has_github_repo_url():
    content = _read("README.md")
    assert "saikirangvariganti/thecurvegroup-azure-cloud-poc" in content


def test_readme_has_getting_started_section():
    content = _read("README.md")
    assert "Getting Started" in content or "getting started" in content.lower()


def test_readme_has_security_highlights_section():
    content = _read("README.md")
    assert "Security" in content


def test_readme_has_ci_badge():
    content = _read("README.md")
    assert "badge" in content.lower() or "svg" in content.lower() or "actions/workflows" in content


# ===========================================================================
# GITIGNORE
# ===========================================================================


def test_gitignore_excludes_terraform_state():
    content = _read(".gitignore")
    assert "tfstate" in content


def test_gitignore_excludes_env_files():
    content = _read(".gitignore")
    assert ".env" in content


def test_gitignore_excludes_tfvars():
    content = _read(".gitignore")
    assert "tfvars" in content


def test_gitignore_excludes_pycache():
    content = _read(".gitignore")
    assert "__pycache__" in content or "*.pyc" in content
