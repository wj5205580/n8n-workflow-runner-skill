#!/usr/bin/env python3
"""
Convert n8n workflow to OpenClaw Skill
Usage: python3 convert_to_skill.py --input workflow.json --output ./my-skill --name "skill-name"
"""

import json
import argparse
from pathlib import Path
from datetime import datetime


def parse_workflow(workflow_path: Path) -> dict:
    """Parse n8n workflow JSON"""
    with open(workflow_path) as f:
        return json.load(f)


def extract_node_info(workflow: dict) -> dict:
    """Extract information about workflow nodes"""
    nodes = workflow.get('nodes', [])
    
    node_types = {}
    triggers = []
    actions = []
    
    for node in nodes:
        node_type = node.get('type', 'unknown')
        node_name = node.get('name', 'Unnamed')
        
        # Categorize nodes
        if 'trigger' in node_type.lower():
            triggers.append({
                'type': node_type,
                'name': node_name,
                'parameters': node.get('parameters', {})
            })
        else:
            actions.append({
                'type': node_type,
                'name': node_name,
                'parameters': node.get('parameters', {})
            })
        
        # Count node types
        if node_type not in node_types:
            node_types[node_type] = 0
        node_types[node_type] += 1
    
    return {
        'total_nodes': len(nodes),
        'node_types': node_types,
        'triggers': triggers,
        'actions': actions
    }


def generate_skill_md(skill_name: str, workflow: dict, node_info: dict) -> str:
    """Generate SKILL.md content"""
    
    workflow_name = workflow.get('name', 'Unnamed Workflow')
    workflow_id = workflow.get('id', 'unknown')
    
    # Generate description from triggers and actions
    triggers_desc = ', '.join([t['name'] for t in node_info['triggers'][:2]])
    actions_desc = ', '.join([a['name'] for a in node_info['actions'][:3]])
    
    description = f"Auto-converted n8n workflow: {workflow_name}. Triggers: {triggers_desc}. Actions: {actions_desc}."
    
    # Build node documentation
    node_docs = []
    for trigger in node_info['triggers']:
        node_docs.append(f"### Trigger: {trigger['name']}\n- Type: {trigger['type']}\n")
    
    for action in node_info['actions'][:5]:  # Limit to first 5 actions
        node_docs.append(f"### Action: {action['name']}\n- Type: {action['type']}\n")
    
    skill_md = f"""---
name: {skill_name}
description: {description}
---

# {skill_name.replace('-', ' ').title()}

Auto-converted from n8n workflow: **{workflow_name}**

## Overview

This skill was automatically generated from an n8n workflow on {datetime.now().strftime('%Y-%m-%d')}.

### Workflow Statistics
- **Total Nodes**: {node_info['total_nodes']}
- **Unique Node Types**: {len(node_info['node_types'])}
- **Triggers**: {len(node_info['triggers'])}
- **Actions**: {len(node_info['actions'])}

## Original n8n Workflow

```json
{{
  "name": "{workflow_name}",
  "id": "{workflow_id}",
  "nodes": {node_info['total_nodes']},
  "nodeTypes": {list(node_info['node_types'].keys())}
}}
```

## Node Structure

{chr(10).join(node_docs)}

## Usage

### Direct Execution

```python
# Load and execute the workflow
import json

def run_workflow():
    with open('workflow.json') as f:
        workflow = json.load(f)
    
    # Execute logic here
    # This is a template - customize based on your needs
    return {{"status": "success", "workflow": workflow['name']}}
```

### Integration with OpenClaw

```bash
# Use the skill
openclaw run {skill_name} --input data.json
```

## Requirements

- n8n instance (optional, for reference)
- Original workflow credentials (if applicable)

## Notes

- This skill was auto-generated. Review and customize for your use case.
- Original workflow may require API keys or credentials.
- Test thoroughly before production use.

## Source

- **Original Workflow**: {workflow_name}
- **Converted**: {datetime.now().isoformat()}
- **Generator**: n8n-workflow-runner/convert_to_skill.py
"""
    
    return skill_md


def generate_readme(skill_name: str, workflow: dict, node_info: dict) -> str:
    """Generate README.md content"""
    
    workflow_name = workflow.get('name', 'Unnamed Workflow')
    
    readme = f"""# {skill_name.replace('-', ' ').title()}

Converted n8n workflow: **{workflow_name}**

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the skill
python3 run.py
```

## Workflow Details

- **Total Nodes**: {node_info['total_nodes']}
- **Triggers**: {len(node_info['triggers'])}
- **Actions**: {len(node_info['actions'])}

## Node Types

```
{chr(10).join([f"- {{k}}: {{v}} nodes" for k, v in list(node_info['node_types'].items())[:10]])}
```

## Configuration

Copy `.env.example` to `.env` and configure your settings.

## License

MIT
"""
    
    return readme


def generate_run_script(skill_name: str) -> str:
    """Generate run.py script"""
    
    script = f'''#!/usr/bin/env python3
"""
{skill_name} - Auto-generated from n8n workflow
Usage: python3 run.py [options]
"""

import json
import argparse
from pathlib import Path


def load_workflow():
    """Load the original n8n workflow"""
    workflow_path = Path(__file__).parent / "workflow.json"
    with open(workflow_path) as f:
        return json.load(f)


def execute_workflow(input_data: dict = None):
    """
    Execute the workflow logic.
    This is a template - customize based on your needs.
    """
    workflow = load_workflow()
    
    # TODO: Implement workflow execution logic
    # This is where you'd translate n8n nodes to Python code
    
    return {{
        "status": "success",
        "workflow_name": workflow.get('name'),
        "input": input_data,
        "message": "Workflow execution template - customize me!"
    }}


def main():
    parser = argparse.ArgumentParser(description='{skill_name} Skill')
    parser.add_argument('--input', '-i', help='Input JSON file')
    parser.add_argument('--output', '-o', help='Output JSON file')
    args = parser.parse_args()
    
    # Load input data
    input_data = None
    if args.input:
        with open(args.input) as f:
            input_data = json.load(f)
    
    # Execute
    result = execute_workflow(input_data)
    
    # Output
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Result saved to {{args.output}}")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
'''
    
    return script


def convert_workflow(input_path: Path, output_dir: Path, skill_name: str):
    """Convert n8n workflow to OpenClaw skill"""
    
    print(f"🔄 Converting: {{input_path}}")
    print(f"📁 Output: {{output_dir}}")
    print(f"🏷️  Skill name: {{skill_name}}")
    
    # Parse workflow
    workflow = parse_workflow(input_path)
    node_info = extract_node_info(workflow)
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate files
    files_to_create = {{
        'SKILL.md': generate_skill_md(skill_name, workflow, node_info),
        'README.md': generate_readme(skill_name, workflow, node_info),
        'run.py': generate_run_script(skill_name),
        'workflow.json': json.dumps(workflow, indent=2),
    }}
    
    for filename, content in files_to_create.items():
        filepath = output_dir / filename
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"  ✅ Created: {{filename}}")
    
    # Create additional template files
    (output_dir / '.env.example').write_text('# Configuration\\n# Add your environment variables here\\n')
    (output_dir / 'requirements.txt').write_text('# Python dependencies\\nrequests>=2.31.0\\n')
    
    print(f"\\n🎉 Skill '{{skill_name}}' created successfully!")
    print(f"\\nNext steps:")
    print(f"  1. cd {{output_dir}}")
    print(f"  2. Review and customize SKILL.md")
    print(f"  3. Implement execution logic in run.py")
    print(f"  4. Test: python3 run.py")
    print(f"  5. Copy to: ~/.agents/skills/{{skill_name}}/")


def main():
    parser = argparse.ArgumentParser(description='Convert n8n workflow to OpenClaw Skill')
    parser.add_argument('--input', '-i', required=True, help='Input n8n workflow JSON file')
    parser.add_argument('--output', '-o', required=True, help='Output directory for skill')
    parser.add_argument('--name', '-n', help='Skill name (default: auto-generated)')
    args = parser.parse_args()
    
    input_path = Path(args.input)
    output_dir = Path(args.output)
    
    if not input_path.exists():
        print(f"❌ Input file not found: {{input_path}}")
        return 1
    
    # Generate skill name if not provided
    skill_name = args.name
    if not skill_name:
        # Extract from filename
        skill_name = input_path.stem.lower().replace('_', '-').replace(' ', '-')
        # Remove leading numbers
        skill_name = '-'.join([p for p in skill_name.split('-') if not p.isdigit()])
        # Clean up
        skill_name = skill_name.strip('-') or 'converted-workflow'
    
    convert_workflow(input_path, output_dir, skill_name)
    return 0


if __name__ == "__main__":
    exit(main())
