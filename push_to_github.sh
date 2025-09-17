#!/bin/bash
# Push Unreal Synoptic Rigger to GitHub
# Run this script after creating the repository on GitHub

echo "🚀 Pushing Unreal Synoptic Rigger to GitHub..."
echo ""

# Check if remote already exists
if git remote get-url origin >/dev/null 2>&1; then
    echo "Remote 'origin' already exists. Updating URL..."
    read -p "Enter your GitHub repository URL (e.g., https://github.com/yourusername/unreal-synoptic-rigger.git): " REPO_URL
    git remote set-url origin "$REPO_URL"
else
    echo "Adding remote 'origin'..."
    read -p "Enter your GitHub repository URL (e.g., https://github.com/yourusername/unreal-synoptic-rigger.git): " REPO_URL
    git remote add origin "$REPO_URL"
fi

echo ""
echo "Pushing to GitHub..."

# Push to main branch
git branch -M main
git push -u origin main

echo ""
echo "✅ Successfully pushed to GitHub!"
echo "Your repository is now available at: $REPO_URL"
echo ""
echo "Next steps:"
echo "1. Go to your repository on GitHub"
echo "2. Update the repository description if needed"
echo "3. Add topics/tags: unreal-engine, rigging, animation, 3d, character, control-rig"
echo "4. Consider adding a GitHub Pages site for documentation"
echo "5. Enable Issues and Discussions if desired"
