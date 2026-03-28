# The Curve Group — Azure Cloud POC

[![CI Pipeline](https://github.com/saikirangvariganti/thecurvegroup-azure-cloud-poc/actions/workflows/ci.yml/badge.svg)](https://github.com/saikirangvariganti/thecurvegroup-azure-cloud-poc/actions/workflows/ci.yml)

A production-grade Azure cloud and DevOps platform POC demonstrating enterprise-level infrastructure automation, security, and observability.

**GitHub:** https://github.com/saikirangvariganti/thecurvegroup-azure-cloud-poc

---

## Architecture Overview

```
Internet
    |
Azure Application Gateway (WAF)
    |
AKS Cluster (thecurvegroup-aks)
    |-- production namespace
    |     |-- thecurvegroup-app (3 replicas)
    |     |-- Prometheus scraping
    |
Azure Key Vault (private endpoint)
    |-- Secrets: db-password, api-key, appinsights-connection-string

Azure VNet (10.0.0.0/16)
    |-- AKS subnet (10.0.1.0/24)
    |-- App Service subnet (10.0.2.0/24)
    |-- Private Endpoints subnet (10.0.3.0/24)

Azure App Service (Linux, P1v3)
    |-- VNet integrated
    |-- Key Vault reference secrets

Azure Monitor + Grafana
    |-- Log Analytics Workspace
    |-- Metric alerts (CPU, Memory, Pod restarts, KV access)
    |-- Grafana dashboard (AKS observability)

Azure Policy
    |-- Require HTTPS on App Service
    |-- Require AKS Azure Policy add-on
    |-- Require Key Vault soft delete
    |-- Require private endpoint for Key Vault

Microsoft Defender for Cloud
    |-- Containers, Key Vaults, App Services, VMs enabled
```

---

## Key Technologies

| Category | Technology |
|----------|-----------|
| IaC | Terraform >= 1.5.0, AzureRM provider ~3.80 |
| Container Orchestration | AKS 1.28, Helm 3.x |
| CI/CD | Azure DevOps multi-stage pipelines, GitHub Actions |
| Security Scanning | Checkov, Bandit, Semgrep |
| Secrets | Azure Key Vault with CSI driver, private endpoints |
| Networking | VNet, private endpoints, NSGs, Network Policies |
| Policy | Azure Policy custom definitions, Defender for Cloud |
| Observability | Azure Monitor, Log Analytics, Grafana, Prometheus |
| Config Management | Ansible with azure.azcollection |

---

## Project Structure

```
thecurvegroup-azure-cloud-poc/
├── terraform/
│   ├── main.tf                    # Root module: resource group + module calls
│   ├── variables.tf               # Input variables
│   ├── outputs.tf                 # Output values
│   └── modules/
│       ├── aks/                   # AKS cluster with Log Analytics, RBAC
│       ├── app_service/           # Linux App Service with VNet integration
│       ├── key_vault/             # Key Vault with private endpoint + DNS
│       ├── vnet/                  # VNet, subnets, NSGs
│       └── policy/                # Azure Policy assignments
├── k8s/
│   ├── deployment.yaml            # App deployment (non-root, resource limits)
│   ├── service.yaml               # ClusterIP service + SecretProviderClass
│   └── ingress.yaml               # App Gateway ingress + NetworkPolicy
├── helm/
│   └── app-chart/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│           ├── deployment.yaml
│           └── _helpers.tpl
├── azure-devops/
│   └── azure-pipelines.yml        # Multi-stage: security scan, test, build, deploy
├── .github/workflows/
│   └── ci.yml                     # GitHub Actions: Checkov, Bandit, pytest, Docker
├── ansible/
│   ├── requirements.yml
│   └── playbooks/
│       ├── azure_setup.yml        # Azure infra configuration, Defender setup
│       └── app_config.yml         # App config, K8s quotas, PDB
├── monitoring/
│   ├── azure_monitor_alert.json   # CPU, memory, pod restart, KV alerts
│   └── grafana_dashboard.json     # AKS observability dashboard
├── policies/
│   └── azure_policy.json          # Custom policy definitions + Defender baseline
├── app/
│   ├── main.py                    # Flask app with Prometheus metrics
│   ├── requirements.txt
│   └── Dockerfile                 # Multi-stage, non-root user
├── tests/
│   └── test_poc.py                # 85+ pytest tests (no live API calls)
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Terraform >= 1.5.0
- Azure CLI >= 2.50.0
- kubectl >= 1.28
- Helm >= 3.12
- Python 3.11+
- Ansible >= 8.0

### Deploy Infrastructure

```bash
# Authenticate to Azure
az login
az account set --subscription <SUBSCRIPTION_ID>

# Initialize and deploy Terraform
cd terraform
terraform init
terraform plan -var="tenant_id=<TENANT_ID>" -var="subscription_id=<SUBSCRIPTION_ID>"
terraform apply -auto-approve

# Get AKS credentials
az aks get-credentials --resource-group thecurvegroup-poc-rg --name thecurvegroup-aks
```

### Run Ansible Configuration

```bash
cd ansible
ansible-galaxy collection install -r requirements.yml
ansible-playbook playbooks/azure_setup.yml
ansible-playbook playbooks/app_config.yml
```

### Deploy Application with Helm

```bash
helm upgrade --install thecurvegroup-app helm/app-chart/ \
  --namespace production \
  --create-namespace \
  --set image.tag=$(git rev-parse --short HEAD) \
  --wait
```

### Run Tests

```bash
pip install pytest pyyaml
pytest tests/ -v
```

---

## Security Highlights

- All Key Vault access via private endpoints (no public network access)
- AKS pods run as non-root with read-only root filesystem
- Checkov and Bandit SAST integrated in CI/CD pipeline
- Azure Policy enforces HTTPS, soft delete, and private endpoints
- Microsoft Defender for Cloud enabled for Containers, Key Vaults, and App Services
- Network Policies restrict pod-to-pod communication
- Workload Identity for Key Vault secret access (no long-lived credentials)

---

## POC by Sai Kiran Goud Variganti
GitHub: https://github.com/saikirangvariganti/thecurvegroup-azure-cloud-poc
