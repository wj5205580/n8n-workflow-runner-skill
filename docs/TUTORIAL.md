# Tutorial: Complete Guide to Using n8n Workflow Runner

## Table of Contents
1. [Getting Started](#getting-started)
2. [Basic Usage](#basic-usage)
3. [Advanced Features](#advanced-features)
4. [Creating Custom Skills](#creating-custom-skills)
5. [Best Practices](#best-practices)

---

## Getting Started

### What You'll Learn

By the end of this tutorial, you'll be able to:
- Browse 4300+ n8n workflows from OpenClaw
- Find workflows for any integration
- Import workflows to your n8n instance
- Convert workflows to reusable OpenClaw skills

### Prerequisites

- OpenClaw installed
- Basic familiarity with n8n (helpful but not required)
- (Optional) n8n instance running

### Installation

```bash
# Install the skill
openclaw skills install n8n-workflow-runner

# Or manually
git clone https://github.com/yourusername/n8n-workflow-runner-skill.git \
  ~/.agents/skills/n8n-workflow-runner
```

---

## Basic Usage

### 1. Exploring the Collection

#### List All Categories

```bash
openclaw run n8n-workflow-runner list
```

You'll see 188 categories including:
- AI & LLM (OpenAI, Claude, Langchain)
- Communication (Slack, Discord, Telegram)
- Data (Airtable, Notion, Google Sheets)
- E-commerce (Shopify, Stripe)
- Development (GitHub, GitLab)

#### Search for Specific Workflows

```bash
# Search for OpenAI workflows
openclaw run n8n-workflow-runner search --keyword openai

# Search for Slack integrations
openclaw run n8n-workflow-runner search --keyword slack

# Search for webhook triggers
openclaw run n8n-workflow-runner search --keyword webhook
```

### 2. Viewing Workflow Details

#### Examine a Workflow

```bash
openclaw run n8n-workflow-runner view \
  --category Code \
  --workflow "1281_Code_Schedule_Monitor_Webhook.json"
```

**What you'll see:**
- Workflow name and description
- Number of nodes
- Node types (triggers, actions)
- Connection structure

### 3. Installing to n8n

#### Import a Single Workflow

```bash
# Make sure n8n is running
openclaw run n8n-workflow-runner install \
  --category Telegram \
  --workflow "telegram_bot.json"
```

#### Batch Import

```bash
# Import all Telegram workflows
for file in ~/.openclaw/workspace/n8n-workflows/workflows/Telegram/*.json; do
  openclaw run n8n-workflow-runner install \
    --category Telegram \
    --workflow "$(basename $file)"
done
```

---

## Advanced Features

### 1. Workflow Analysis

#### Check Complexity

```python
# Analyze workflow complexity
python3 scripts/analyze_workflows.py \
  --min-nodes 10 \
  --max-nodes 50 \
  --output report.json
```

#### Find Similar Workflows

```bash
# Find workflows with similar structure
openclaw run n8n-workflow-runner find-similar \
  --workflow "my_workflow.json" \
  --threshold 0.8
```

### 2. Custom Filtering

#### Filter by Criteria

```bash
# Find simple workflows (fewer than 10 nodes)
openclaw run n8n-workflow-runner list \
  --max-nodes 10 \
  --trigger-type webhook

# Find AI-related workflows
openclaw run n8n-workflow-runner search \
  --keyword "openai OR claude OR gpt" \
  --min-nodes 5
```

### 3. Exporting Data

#### Export Workflow List

```bash
# Export to CSV
openclaw run n8n-workflow-runner list \
  --format csv \
  --output workflows.csv

# Export to JSON
openclaw run n8n-workflow-runner list \
  --format json \
  --output workflows.json
```

---

## Creating Custom Skills

### Tutorial: Convert Workflow to Skill

#### Step 1: Find a Workflow

```bash
# Search for a monitoring workflow
openclaw run n8n-workflow-runner search \
  --keyword "monitoring slack"
```

#### Step 2: Convert It

```bash
# Convert to OpenClaw skill
python3 ~/.agents/skills/n8n-workflow-runner/scripts/convert_to_skill.py \
  --input ~/.openclaw/workspace/n8n-workflows/workflows/Code/1281_Code_Schedule_Monitor_Webhook.json \
  --output ~/my-monitoring-skill \
  --name "news-monitor"
```

#### Step 3: Customize the Skill

Edit `~/my-monitoring-skill/run.py`:

```python
def execute_workflow(input_data: dict = None):
    """Monitor news and send alerts"""
    # Add your custom logic here
    keywords = input_data.get('keywords', ['AI', 'tech'])
    
    # Implementation...
    return {"status": "success", "keywords": keywords}
```

#### Step 4: Test

```bash
cd ~/my-monitoring-skill
python3 run.py --input '{"keywords": ["AI"]}'
```

#### Step 5: Install to OpenClaw

```bash
# Copy to skills directory
cp -r ~/my-monitoring-skill ~/.agents/skills/

# Use it
openclaw run news-monitor --input '{"keywords": ["blockchain"]}'
```

---

## Best Practices

### 1. Choosing Workflows

**Do:**
- ✓ Start with simple workflows (5-10 nodes)
- ✓ Check node documentation
- ✓ Test in development first
- ✓ Review required credentials

**Don't:**
- ✗ Import production workflows without testing
- ✗ Ignore credential requirements
- ✗ Skip reading workflow descriptions

### 2. Security

```bash
# Always check for sensitive data
openclaw run n8n-workflow-runner scan \
  --workflow "workflow.json" \
  --check-credentials

# Review before importing
openclaw run n8n-workflow-runner view \
  --category Category \
  --workflow "file.json" \
```

### 3. Organization

```bash
# Create collections
mkdir -p my-workflows/{ai,communication,data}

# Copy relevant workflows
cp n8n-workflows/workflows/Openai/*.json my-workflows/ai/
cp n8n-workflows/workflows/Slack/*.json my-workflows/communication/
```

### 4. Version Control

```bash
# Track your workflow modifications
git init my-workflows
git add .
git commit -m "Initial workflow collection"

# Tag versions
git tag -a v1.0 -m "Production workflows"
```

---

## Troubleshooting

### Common Issues

#### "Workflow not found"

```bash
# Verify the workflow exists
ls ~/.openclaw/workspace/n8n-workflows/workflows/Category/

# Re-download if missing
git clone https://github.com/zie619/n8n-workflows.git \
  ~/.openclaw/workspace/n8n-workflows
```

#### "Cannot connect to n8n"

```bash
# Check n8n status
curl http://localhost:5678/healthz

# Set correct host
export N8N_HOST=http://your-n8n-server:5678
```

#### "Import fails"

```bash
# Validate JSON
cat workflow.json | jq

# Check n8n version compatibility
n8n --version
```

---

## Next Steps

### Learn More

- [n8n Documentation](https://docs.n8n.io)
- [OpenClaw Skills Guide](https://docs.openclaw.ai/skills)
- [Workflow Examples](examples/)

### Contribute

- Report issues on GitHub
- Submit new workflow discoveries
- Improve documentation
- Share your custom skills

---

**Happy Automating! 🤖**
