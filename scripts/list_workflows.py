#!/usr/bin/env python3
"""
List and search n8n workflows
Usage: python3 list_workflows.py [--search KEYWORD] [--category CATEGORY]
"""

import os
import sys
import json
from pathlib import Path
from collections import Counter

WORKFLOWS_DIR = Path.home() / ".openclaw/workspace/n8n-workflows/workflows"

def get_all_categories():
    """Get all workflow categories"""
    if not WORKFLOWS_DIR.exists():
        print(f"❌ Workflows directory not found: {WORKFLOWS_DIR}")
        return []
    
    categories = [d.name for d in WORKFLOWS_DIR.iterdir() if d.is_dir()]
    return sorted(categories)

def get_workflows_in_category(category):
    """Get all workflows in a category"""
    category_dir = WORKFLOWS_DIR / category
    if not category_dir.exists():
        return []
    
    workflows = []
    for file in category_dir.glob("*.json"):
        try:
            with open(file) as f:
                data = json.load(f)
                workflows.append({
                    'file': file.name,
                    'name': data.get('name', 'Unnamed'),
                    'nodes': len(data.get('nodes', [])),
                    'category': category
                })
        except:
            workflows.append({
                'file': file.name,
                'name': 'Error reading',
                'nodes': 0,
                'category': category
            })
    return workflows

def search_workflows(keyword):
    """Search workflows by keyword"""
    results = []
    keyword_lower = keyword.lower()
    
    for category in get_all_categories():
        if keyword_lower in category.lower():
            results.extend(get_workflows_in_category(category))
        else:
            for wf in get_workflows_in_category(category):
                if keyword_lower in wf['name'].lower() or keyword_lower in wf['file'].lower():
                    results.append(wf)
    
    return results

def count_workflows():
    """Count total workflows"""
    total = 0
    category_counts = Counter()
    
    for category in get_all_categories():
        count = len(list((WORKFLOWS_DIR / category).glob("*.json")))
        total += count
        category_counts[category] = count
    
    return total, category_counts

def main():
    import argparse
    parser = argparse.ArgumentParser(description='List n8n workflows')
    parser.add_argument('--search', '-s', help='Search keyword')
    parser.add_argument('--category', '-c', help='Filter by category')
    parser.add_argument('--stats', action='store_true', help='Show statistics')
    args = parser.parse_args()
    
    print("🔄 n8n Workflow Browser")
    print("=" * 60)
    
    if args.stats:
        total, counts = count_workflows()
        print(f"\n📊 Statistics:")
        print(f"  Total Workflows: {total}")
        print(f"  Categories: {len(counts)}")
        print(f"\n  Top 10 Categories:")
        for cat, count in counts.most_common(10):
            print(f"    {cat}: {count} workflows")
        return
    
    if args.search:
        print(f"\n🔍 Searching for: '{args.search}'")
        results = search_workflows(args.search)
        print(f"  Found {len(results)} workflows\n")
        
        for wf in results[:20]:  # Show first 20
            print(f"  📄 {wf['category']}/{wf['file']}")
            print(f"     Name: {wf['name']}")
            print(f"     Nodes: {wf['nodes']}")
            print()
        
        if len(results) > 20:
            print(f"  ... and {len(results) - 20} more")
    
    elif args.category:
        print(f"\n📁 Category: {args.category}")
        workflows = get_workflows_in_category(args.category)
        print(f"  {len(workflows)} workflows\n")
        
        for wf in workflows[:20]:
            print(f"  📄 {wf['file']}")
            print(f"     Name: {wf['name']}")
            print(f"     Nodes: {wf['nodes']}")
            print()
    
    else:
        categories = get_all_categories()
        print(f"\n📂 Available Categories ({len(categories)} total):")
        print()
        
        # Display in columns
        cols = 3
        for i in range(0, len(categories), cols):
            row = categories[i:i+cols]
            print("  " + "  |  ".join(f"{cat:20s}" for cat in row))
        
        print(f"\n💡 Usage:")
        print(f"  python3 list_workflows.py --category Airtable")
        print(f"  python3 list_workflows.py --search openai")
        print(f"  python3 list_workflows.py --stats")

if __name__ == "__main__":
    main()
