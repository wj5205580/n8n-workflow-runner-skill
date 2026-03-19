#!/bin/bash
# Push n8n-workflow-runner skill to GitHub
# Usage: bash push_to_github.sh [GITHUB_USERNAME] [REPO_NAME]

set -e

GITHUB_USER="${1:-yourusername}"
REPO_NAME="${2:-n8n-workflow-runner-skill}"
SKILL_DIR="$HOME/.agents/skills/n8n-workflow-runner"

echo "🚀 Pushing n8n-workflow-runner skill to GitHub"
echo "=============================================="
echo "GitHub User: $GITHUB_USER"
echo "Repo Name: $REPO_NAME"
echo "Skill Directory: $SKILL_DIR"
echo ""

# Check if directory exists
if [ ! -d "$SKILL_DIR" ]; then
    echo "❌ Skill directory not found: $SKILL_DIR"
    exit 1
fi

cd "$SKILL_DIR"

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    git branch -m main
fi

# Create .gitignore if needed
if [ ! -f ".gitignore" ]; then
    echo "📝 Creating .gitignore..."
    cat > .gitignore << EOF
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Environment
.env
.env.local

# Testing
.pytest_cache/
.coverage
htmlcov/

# n8n workflows (large files)
# Uncomment if you don't want to include workflow files
# workflows/*.json
EOF
fi

# Configure git
echo "⚙️  Configuring git..."
git config user.email "openclaw@example.com" 2>/dev/null || true
git config user.name "OpenClaw Agent" 2>/dev/null || true

# Add all files
echo "➕ Adding files..."
git add -A

# Commit
if git diff --cached --quiet; then
    echo "ℹ️  No changes to commit"
else
    echo "💾 Committing changes..."
    git commit -m "Initial commit: n8n-workflow-runner skill

Features:
- Browse 4300+ n8n workflows
- Search by category and keyword
- View workflow details
- Install to n8n instance
- Convert to OpenClaw skills

Generated from zie619/n8n-workflows collection"
fi

# Check if remote exists
if ! git remote get-url origin > /dev/null 2>&1; then
    echo "🔗 Adding remote origin..."
    git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
fi

echo ""
echo "=============================================="
echo "📋 Next Steps:"
echo "=============================================="
echo ""
echo "1. Create repository on GitHub:"
echo "   https://github.com/new"
echo "   Name: $REPO_NAME"
echo "   Visibility: Public (or Private)"
echo "   ☑️ Initialize with README (optional)"
echo ""
echo "2. Push to GitHub:"
echo "   cd $SKILL_DIR"
echo "   git push -u origin main"
echo ""
echo "3. (Optional) If you get permission error, use SSH:"
echo "   git remote set-url origin git@github.com:$GITHUB_USER/$REPO_NAME.git"
echo "   git push -u origin main"
echo ""
echo "4. Verify on GitHub:"
echo "   https://github.com/$GITHUB_USER/$REPO_NAME"
echo ""
echo "=============================================="

# Check if gh CLI is available
if command -v gh > /dev/null 2>&1; then
    echo "🤔 Would you like to create the GitHub repo automatically? (y/n)"
    read -r response
    if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
        echo "📦 Creating GitHub repository..."
        gh repo create "$REPO_NAME" --public --source=. --push || {
            echo "⚠️  Auto-creation failed. Please create manually."
        }
    fi
else
    echo "💡 Tip: Install GitHub CLI for automatic repo creation:"
    echo "   brew install gh  # macOS"
    echo "   gh auth login"
fi

echo ""
echo "✅ Skill package ready for GitHub!"
