---
name: n8n-workflow-runner
description: Run and execute n8n workflows from the zie619/n8n-workflows collection. Access 4300+ automation workflows for various integrations and use cases. Use when you need to find, browse, or execute n8n automation workflows.
---

# n8n Workflow Runner

Access and execute workflows from the comprehensive n8n workflow collection by zie619.

## Overview

This skill provides access to **4300+ n8n workflows** covering:
- **365+ integrations** (Airtable, Slack, Discord, Notion, etc.)
- **AI Agent workflows** (OpenAI, Claude, LangChain integrations)
- **Automation patterns** (scheduled tasks, webhooks, data processing)
- **Business workflows** (CRM, marketing, finance)

## Workflow Categories

Browse workflows by integration:

```bash
# List all available categories
ls ~/.openclaw/workspace/n8n-workflows/workflows/

# Popular categories:
# - Activecampaign, Airtable, Asana (CRM/Project Management)
# - Openai, Claude, Langchain (AI/LLM)
# - Discord, Slack, Telegram (Messaging)
# - Github, Gitlab (Development)
# - Google, Sheets, Gmail (Google Workspace)
# - Notion, Obsidian (Knowledge Management)
# - Shopify, Woocommerce (E-commerce)
# - Stripe, Paypal (Payments)
# - Twitter, Linkedin, Instagram (Social Media)
```

## Usage

### 1. Browse Available Workflows

```bash
# List all workflow categories
python3 ~/.agents/skills/n8n-workflow-runner/scripts/list_workflows.py

# Search for specific integration
python3 ~/.agents/skills/n8n-workflow-runner/scripts/list_workflows.py --search "openai"
```

### 2. View Workflow Details

```bash
# View a specific workflow
python3 ~/.agents/skills/n8n-workflow-runner/scripts/view_workflow.py \
  --category Airtable \
  --workflow "0756_Airtable_Create_Triggered.json"
```

### 3. Execute Workflow

```bash
# Run a workflow (requires n8n instance)
n8n execute --file ~/.openclaw/workspace/n8n-workflows/workflows/Airtable/0756_Airtable_Create_Triggered.json
```

### 4. Import to Your n8n Instance

```bash
# Import workflow to running n8n
curl -X POST http://localhost:5678/api/v1/workflows \
  -H "Content-Type: application/json" \
  -d @~/.openclaw/workspace/n8n-workflows/workflows/Airtable/0756_Airtable_Create_Triggered.json
```

## Quick Reference

### Common Workflow Patterns

| Pattern | Description | Example Categories |
|---------|-------------|-------------------|
| **Webhook Triggers** | HTTP endpoint triggers | Webhook, Http |
| **Scheduled Jobs** | Cron-based automation | Schedule, Cron |
| **AI Processing** | LLM integration | Openai, Claude, Langchain |
| **Data Sync** | Database/API synchronization | Airtable, Notion, Sheets |
| **Notifications** | Alert and messaging | Slack, Discord, Email |
| **CRM Automation** | Customer management | Hubspot, Salesforce, Activecampaign |

### Popular Workflows

```bash
# AI Content Generation
workflows/Openai/*.json

# Social Media Automation
workflows/Twitter/*.json
workflows/Linkedin/*.json
workflows/Instagram/*.json

# E-commerce Automation
workflows/Shopify/*.json
workflows/Woocommerce/*.json
workflows/Stripe/*.json

# Development Workflows
workflows/Github/*.json
workflows/Gitlab/*.json
workflows/Jira/*.json
```

## Workflow Structure

Each workflow JSON contains:
- `nodes`: Workflow steps and configurations
- `connections`: Node connections and data flow
- `settings`: Execution settings
- `tags`: Categorization tags
- `name`: Human-readable name

Example structure:
```json
{
  "name": "My Workflow",
  "nodes": [
    {
      "parameters": {...},
      "type": "n8n-nodes-base.webhook",
      "typeVersion": 1
    }
  ],
  "connections": {...},
  "settings": {...}
}
```

## Integration with OpenClaw

### Use n8n Workflows as OpenClaw Tasks

```python
# Example: Trigger n8n workflow from OpenClaw
import requests

def trigger_n8n_workflow(workflow_id, data):
    """Trigger an n8n workflow execution"""
    response = requests.post(
        f"http://localhost:5678/api/v1/workflows/{workflow_id}/execute",
        json=data
    )
    return response.json()
```

### Convert n8n Workflow to OpenClaw Skill

```bash
# Convert specific workflow to skill template
python3 ~/.agents/skills/n8n-workflow-runner/scripts/convert_to_skill.py \
  --input workflows/Openai/my_workflow.json \
  --output ~/.agents/skills/my-automation/
```

## Setup Requirements

### Option 1: Use Existing n8n Instance

If you already have n8n running, just import the workflows:
```bash
# Import all workflows from a category
for file in ~/.openclaw/workspace/n8n-workflows/workflows/Airtable/*.json; do
  curl -X POST http://your-n8n:5678/api/v1/workflows \
    -H "Content-Type: application/json" \
    -d @$file
done
```

### Option 2: Run n8n Locally

```bash
# Run n8n with Docker
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n
```

Then access at http://localhost:5678

### Option 3: Use n8n Cloud

Sign up at https://n8n.io/cloud and import workflows via UI.

## Tips

1. **Start Simple**: Begin with single-trigger workflows before complex multi-step ones
2. **Test First**: Always test workflows in development environment
3. **Check Credentials**: Most workflows require API keys/credentials
4. **Read Notes**: Many workflows include setup instructions in their `name` field
5. **Customize**: Workflows are templates - modify for your specific use case

## Troubleshooting

### Workflow Won't Import
- Check n8n version compatibility
- Verify JSON is valid: `cat workflow.json | jq`
- Check for required credentials

### Execution Fails
- Review node-specific error messages
- Check API rate limits
- Verify all required parameters are set

### Performance Issues
- Split large workflows into smaller sub-workflows
- Use batch processing for large datasets
- Enable execution logging for debugging

## Resources

- **Browse Online**: https://zie619.github.io/n8n-workflows
- **Original Repo**: https://github.com/zie619/n8n-workflows
- **n8n Documentation**: https://docs.n8n.io
- **Community**: https://community.n8n.io

---

*4300+ workflows ready to automate your tasks!*
