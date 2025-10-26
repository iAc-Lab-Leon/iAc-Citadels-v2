#!/bin/bash
# Script to create GitHub repository and push

echo "=========================================="
echo "GitHub Repository Setup"
echo "=========================================="
echo ""

# Check if gh CLI is installed
if command -v gh &> /dev/null; then
    echo "✅ GitHub CLI found"
    echo ""
    echo "Creating repository and pushing..."
    
    # Create repository and push
    gh repo create iAc-Citadels-v2 \
        --public \
        --description "iAc Citadels v2.0 - Multi-Citadel Data Processing & AI Integration System" \
        --source=. \
        --push
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Repository created and pushed successfully!"
        echo "🌐 View at: https://github.com/$(gh api user -q .login)/iAc-Citadels-v2"
    else
        echo "❌ Failed to create repository"
        echo "You may need to authenticate: gh auth login"
    fi
else
    echo "❌ GitHub CLI not found"
    echo ""
    echo "=========================================="
    echo "Manual Setup Instructions"
    echo "=========================================="
    echo ""
    echo "Option 1: Install GitHub CLI"
    echo "  sudo apt install gh"
    echo "  gh auth login"
    echo "  ./CREATE_AND_PUSH.sh"
    echo ""
    echo "Option 2: Manual Creation"
    echo "  1. Go to: https://github.com/new"
    echo "  2. Repository name: iAc-Citadels-v2"
    echo "  3. Description: iAc Citadels v2.0 - Multi-Citadel Data Processing & AI Integration System"
    echo "  4. Choose Public or Private"
    echo "  5. DO NOT initialize with README"
    echo "  6. Click 'Create repository'"
    echo ""
    echo "  Then run:"
    echo "  git push -u origin main"
    echo ""
    echo "=========================================="
fi
