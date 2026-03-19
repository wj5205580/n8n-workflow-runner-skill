# n8n Workflow Runner for OpenClaw

<div align="center">

![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-blue?style=for-the-badge)
![n8n](https://img.shields.io/badge/n8n-Workflows-orange?style=for-the-badge&logo=n8n)
![Workflows](https://img.shields.io/badge/Workflows-4300+-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-purple?style=for-the-badge)

### Access 4300+ n8n Automation Workflows from OpenClaw

**[Installation](#installation)** • **[Quick Start](#quick-start)** • **[Documentation](#documentation)** • **[Contributing](#contributing)**

</div>

---

## 🎯 What is This?

This OpenClaw Skill provides seamless access to the comprehensive [zie619/n8n-workflows](https://github.com/zie619/n8n-workflows) collection, featuring **4300+ ready-to-use automation workflows** directly from your OpenClaw agent.

### Why Use This Skill?

- 🚀 **Instant Access**: Browse 4300+ workflows without leaving OpenClaw
- 🔍 **Smart Search**: Find workflows by integration, use case, or keyword
- 📋 **Detailed Info**: View workflow structure, nodes, and requirements
- ⚡ **One-Click Install**: Import workflows to your n8n instance
- 🤖 **AI-Powered**: Natural language discovery of automation patterns

---

## 📦 Installation

### Prerequisites

- OpenClaw installed and configured
- Python 3.9+
- (Optional) n8n instance for workflow execution

### Install via ClawHub

```bash
# Install from ClawHub
openclaw skills install n8n-workflow-runner
```

### Manual Installation

```bash
# Clone to skills directory
git clone https://github.com/yourusername/n8n-workflow-runner-skill.git \
  ~/.agents/skills/n8n-workflow-runner

# Install dependencies
cd ~/.agents/skills/n8n-workflow-runner
pip install -r requirements.txt

# Download workflow collection
git clone https://github.com/zie619/n8n-workflows.git \
  ~/.openclaw/workspace/n8n-workflows
```

---

## 🚀 Quick Start

### 1. Browse Available Workflows

```bash
# List all workflow categories
openclaw run n8n-workflow-runner list

# Or use the script directly
python3 ~/.agents/skills/n8n-workflow-runner/scripts/list_workflows.py
```

**Output:**
```
📂 Available Categories (188 total):

Activecampaign    | Acuityscheduling  | Affinity          
Aggregate         | Airtable          | Airtoptool        
Amqp              | Apitemplateio     | Asana             
Automate          | Automation        | Autopilot        
...
```

### 2. Search for Specific Workflows

```bash
# Search for OpenAI integrations
openclaw run n8n-workflow-runner search --keyword "openai"

# Output: 106 workflows found
```

### 3. View Workflow Details

```bash
# View specific workflow
openclaw run n8n-workflow-runner view \
  --category Code \
  --workflow "1281_Code_Schedule_Monitor_Webhook.json"
```

**Output:**
```
📋 Workflow: AI-Powered Information Monitoring with OpenAI, Google Sheets, Jina AI and Slack
======================================================================
📁 File: Code/1281_Code_Schedule_Monitor_Webhook.json
📊 Nodes: 31
🏷️  Tags: ai, monitoring, slack

🔧 Node Types:
  - Schedule Trigger
  - HTTP Request
  - Code
  - Google Sheets
  - Slack
```

### 4. Import to n8n

```bash
# Install workflow to your n8n instance
openclaw run n8n-workflow-runner install \
  --category Airtable \
  --workflow "0756_Airtable_Create_Triggered.json" \
  --n8n-host http://localhost:5678
```

---

## 📚 Documentation

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `list` | List all categories | `list --stats` |
| `search` | Search workflows | `search --keyword slack` |
| `view` | View workflow details | `view --category Http --workflow file.json` |
| `install` | Install to n8n | `install --category Telegram --workflow bot.json` |
| `convert` | Convert to OpenClaw skill | `convert --input workflow.json --output ./skill` |

### Workflow Categories

#### 🤖 AI & LLM
- **OpenAI** - GPT integration workflows
- **Claude** - Anthropic Claude workflows
- **Langchain** - Langchain agent workflows
- **Lmchat** - Language model chat workflows

#### 💬 Messaging & Communication
- **Slack** - Slack bot and notification workflows
- **Discord** - Discord automation
- **Telegram** - Telegram bot workflows
- **Email** - Email automation

#### 📊 Data & Storage
- **Airtable** - Airtable integration
- **Notion** - Notion database workflows
- **Google Sheets** - Spreadsheet automation
- **Postgres** - Database workflows

#### 🛒 E-commerce
- **Shopify** - Store automation
- **Woocommerce** - WordPress e-commerce
- **Stripe** - Payment processing
- **Paypal** - PayPal integration

#### 🔧 Development
- **GitHub** - GitHub automation
- **GitLab** - GitLab workflows
- **Jira** - Project management
- **Webhook** - Custom webhook handlers

### Advanced Usage

#### Convert n8n Workflow to OpenClaw Skill

```python
# Convert any n8n workflow to reusable OpenClaw skill
python3 scripts/convert_to_skill.py \
  --input workflows/Openai/my_workflow.json \
  --output ~/.agents/skills/my-custom-automation/
```

#### Batch Import

```bash
# Import all workflows from a category
for file in ~/.openclaw/workspace/n8n-workflows/workflows/Telegram/*.json; do
  openclaw run n8n-workflow-runner install \
    --category Telegram \
    --workflow "$(basename $file)"
done
```

#### Workflow Analysis

```python
# Analyze workflow complexity
python3 scripts/analyze_workflows.py \
  --min-nodes 10 \
  --max-nodes 50 \
  --output report.json
```

---

## 🎓 Tutorial: Building Your First Automation

### Tutorial 1: Set Up AI Content Monitoring

**Goal**: Automatically monitor news and send summaries to Slack

**Steps**:

1. **Find the workflow**:
   ```bash
   openclaw run n8n-workflow-runner search \
     --keyword "monitoring slack openai"
   ```

2. **View details**:
   ```bash
   openclaw run n8n-workflow-runner view \
     --category Code \
     --workflow "1281_Code_Schedule_Monitor_Webhook.json"
   ```

3. **Install to n8n**:
   ```bash
   openclaw run n8n-workflow-runner install \
     --category Code \
     --workflow "1281_Code_Schedule_Monitor_Webhook.json"
   ```

4. **Configure in n8n**:
   - Set up OpenAI API key
   - Configure Google Sheets connection
   - Add Slack webhook URL
   - Set monitoring schedule

### Tutorial 2: Create Custom Telegram Bot

**Goal**: Build a Telegram bot that responds to commands

1. **Search bot workflows**:
   ```bash
   openclaw run n8n-workflow-runner search \
     --keyword "telegram bot command"
   ```

2. **Review and customize**:
   - View workflow structure
   - Identify trigger nodes
   - Plan custom responses

3. **Deploy**:
   ```bash
   openclaw run n8n-workflow-runner install \
     --category Telegram \
     --workflow "your_selected_bot.json"
   ```

### Tutorial 3: Convert to OpenClaw Skill

**Goal**: Turn a workflow into reusable OpenClaw capability

```python
# 1. Convert workflow
python3 scripts/convert_to_skill.py \
  --input workflows/Code/my_monitor.json \
  --name "news-monitor" \
  --output ~/.agents/skills/news-monitor/

# 2. Use in OpenClaw
# Now you can: openclaw run news-monitor --keywords "AI,tech"
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `N8N_HOST` | Your n8n instance URL | `http://localhost:5678` |
| `N8N_API_KEY` | n8n API key (if required) | - |
| `WORKFLOWS_PATH` | Path to workflow files | `~/.openclaw/workspace/n8n-workflows` |

### Setup n8n

#### Option 1: Docker (Recommended)

```bash
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n
```

#### Option 2: npm

```bash
npm install n8n -g
n8n start
```

#### Option 3: n8n Cloud

Sign up at [n8n.io/cloud](https://n8n.io/cloud)

---

## 📊 Statistics

```
📈 Repository Stats
==================
Total Workflows:     2,061
Categories:          188
Unique Integrations: 311
Total Nodes:         30,774

Top Categories:
  Manual:        391 workflows
  Code:          183 workflows
  Http:          176 workflows
  Telegram:      119 workflows
  Webhook:       65 workflows
```

---

## 🤝 Contributing

We welcome contributions! Here's how to help:

### Report Issues

Found a bug or have a suggestion? [Open an issue](https://github.com/yourusername/n8n-workflow-runner-skill/issues)

### Add Features

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Improve Documentation

- Fix typos
- Add examples
- Translate to other languages
- Create video tutorials

---

## 🐛 Troubleshooting

### Common Issues

#### "Workflow not found"
```bash
# Verify workflow collection is downloaded
ls ~/.openclaw/workspace/n8n-workflows/workflows/

# If missing, download it:
git clone https://github.com/zie619/n8n-workflows.git \
  ~/.openclaw/workspace/n8n-workflows
```

#### "Cannot connect to n8n"
```bash
# Check n8n is running
curl http://localhost:5678/healthz

# Verify N8N_HOST environment variable
echo $N8N_HOST
```

#### "Import failed"
- Check n8n version compatibility
- Verify workflow JSON is valid
- Ensure you have proper permissions

### Getting Help

- 📖 [Full Documentation](docs/README.md)
- 💬 [Discussions](https://github.com/yourusername/n8n-workflow-runner-skill/discussions)
- 🐛 [Issue Tracker](https://github.com/yourusername/n8n-workflow-runner-skill/issues)

---

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

The workflow collection is from [zie619/n8n-workflows](https://github.com/zie619/n8n-workflows) (MIT License).

---

## 🙏 Acknowledgments

- [zie619](https://github.com/zie619) for the amazing workflow collection
- [n8n](https://n8n.io) for the powerful automation platform
- [OpenClaw](https://openclaw.ai) for the agent framework

---

<div align="center">

**[⬆ Back to Top](#n8n-workflow-runner-for-openclaw)**

Made with ❤️ for the automation community

</div>
