#!/usr/bin/env python3
"""
View details of a specific n8n workflow
Usage: python3 view_workflow.py --category CATEGORY --workflow WORKFLOW_FILE
"""

import os
import sys
import json
from pathlib import Path

WORKFLOWS_DIR = Path.home() / ".openclaw/workspace/n8n-workflows/workflows"

def view_workflow(category, workflow_file):
    """View workflow details"""
    workflow_path = WORKFLOWS_DIR / category / workflow_file
    
    if not workflow_path.exists():
        print(f"❌ Workflow not found: {workflow_path}")
        return
    
    try:
        with open(workflow_path) as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON: {e}")
        return
    
    print("=" * 70)
    print(f"📋 Workflow: {data.get('name', 'Unnamed')}")
    print("=" * 70)
    
    # Basic info
    print(f"\n📁 File: {category}/{workflow_file}")
    print(f"🏷️  ID: {data.get('id', 'N/A')}")
    print(f"📊 Version: {data.get('versionId', 'N/A')}")
    
    # Tags
    tags = data.get('tags', [])
    if tags:
        print(f"\n🏷️  Tags: {', '.join(tags)}")
    
    # Nodes
    nodes = data.get('nodes', [])
    print(f"\n🔧 Nodes ({len(nodes)} total):")
    print("-" * 70)
    
    node_types = {}
    for node in nodes:
        node_type = node.get('type', 'unknown')
        node_name = node.get('name', 'Unnamed')
        
        if node_type not in node_types:
            node_types[node_type] = []
        node_types[node_type].append(node_name)
    
    for node_type, names in sorted(node_types.items()):
        print(f"\n  {node_type}:")
        for name in names[:5]:  # Show first 5
            print(f"    - {name}")
        if len(names) > 5:
            print(f"    ... and {len(names) - 5} more")
    
    # Settings
    settings = data.get('settings', {})
    if settings:
        print(f"\n⚙️  Settings:")
        print("-" * 70)
        for key, value in settings.items():
            print(f"  {key}: {value}")
    
    # Statistics
    print(f"\n📈 Statistics:")
    print("-" * 70)
    print(f"  Total Nodes: {len(nodes)}")
    print(f"  Unique Node Types: {len(node_types)}")
    
    # Connections
    connections = data.get('connections', {})
    if connections:
        connection_count = sum(len(v) for v in connections.values() if isinstance(v, list))
        print(f"  Connections: {connection_count}")
    
    # Static data
    static_data = data.get('staticData', None)
    if static_data:
        print(f"  Has Static Data: Yes")
    
    print("\n" + "=" * 70)
    print("💡 To use this workflow:")
    print(f"  1. Import to n8n: curl -X POST http://localhost:5678/api/v1/workflows \\")
    print(f"       -H 'Content-Type: application/json' -d @{workflow_path}")
    print(f"  2. Or copy the file to your n8n workflows directory")
    print("=" * 70)

def main():
    import argparse
    parser = argparse.ArgumentParser(description='View n8n workflow details')
    parser.add_argument('--category', '-c', required=True, help='Category name')
    parser.add_argument('--workflow', '-w', required=True, help='Workflow filename')
    args = parser.parse_args()
    
    view_workflow(args.category, args.workflow)

if __name__ == "__main__":
    main()
