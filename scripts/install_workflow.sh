#!/bin/bash
# Quick install script for n8n workflows
# Usage: bash install_workflow.sh [CATEGORY] [WORKFLOW_FILE]

N8N_HOST="${N8N_HOST:-http://localhost:5678}"
WORKFLOWS_DIR="$HOME/.openclaw/workspace/n8n-workflows/workflows"

if [ $# -eq 0 ]; then
    echo "🔄 n8n Workflow Installer"
    echo "========================"
    echo ""
    echo "Usage:"
    echo "  bash install_workflow.sh CATEGORY WORKFLOW_FILE"
    echo "  bash install_workflow.sh --list"
    echo "  bash install_workflow.sh --category CATEGORY"
    echo ""
    echo "Examples:"
    echo "  bash install_workflow.sh Airtable 0756_Airtable_Create_Triggered.json"
    echo "  bash install_workflow.sh --list"
    echo "  bash install_workflow.sh --category Openai"
    echo ""
    echo "Environment:"
    echo "  N8N_HOST - n8n instance URL (default: http://localhost:5678)"
    exit 0
fi

# List all categories
if [ "$1" == "--list" ]; then
    echo "📂 Available Categories:"
    ls -1 "$WORKFLOWS_DIR" | head -20
    echo "..."
    echo "Total: $(ls -1 "$WORKFLOWS_DIR" | wc -l) categories"
    exit 0
fi

# List workflows in category
if [ "$1" == "--category" ]; then
    CATEGORY="$2"
    echo "📁 Category: $CATEGORY"
    echo "========================"
    ls -1 "$WORKFLOWS_DIR/$CATEGORY" | head -20
    echo "Total: $(ls -1 "$WORKFLOWS_DIR/$CATEGORY" | wc -l) workflows"
    exit 0
fi

# Install specific workflow
CATEGORY="$1"
WORKFLOW_FILE="$2"
WORKFLOW_PATH="$WORKFLOWS_DIR/$CATEGORY/$WORKFLOW_FILE"

if [ ! -f "$WORKFLOW_PATH" ]; then
    echo "❌ Workflow not found: $WORKFLOW_PATH"
    exit 1
fi

echo "📋 Installing workflow: $CATEGORY/$WORKFLOW_FILE"
echo "🎯 Target: $N8N_HOST"
echo ""

# Check if n8n is running
if ! curl -s "$N8N_HOST/healthz" > /dev/null; then
    echo "⚠️  Warning: n8n not responding at $N8N_HOST"
    echo "   Make sure n8n is running before importing workflows"
    echo ""
fi

# Import workflow
echo "🚀 Importing workflow..."
RESPONSE=$(curl -s -w "\n%{http_code}" -X POST "$N8N_HOST/api/v1/workflows" \
    -H "Content-Type: application/json" \
    -d @"$WORKFLOW_PATH")

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" == "200" ]; then
    echo "✅ Workflow imported successfully!"
    echo ""
    echo "📊 Response:"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
else
    echo "❌ Import failed (HTTP $HTTP_CODE)"
    echo ""
    echo "Response:"
    echo "$BODY" | python3 -m json.tool 2>/dev/null || echo "$BODY"
fi
