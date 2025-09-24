#!/bin/bash
# Connect to GitHub and push the repository

echo "🚀 Connecting Unreal Synoptic Rigger to GitHub..."
echo ""

# Get the GitHub repository URL from user
read -p "https://github.com/muddwallprod14/tests.git"

if [ -z "$REPO_URL" ]; then
    echo "❌ No URL provided. Exiting."
    exit 1
fi

echo ""
echo "Adding remote repository..."
git remote add origin "$REPO_URL"

echo "Setting main branch..."
git branch -M main

echo "Pushing to GitHub..."
git push -u origin main

echo ""
echo "✅ Successfully pushed to GitHub!"
echo "Your repository is now available at: $REPO_URL"
echo ""
echo "🎉 Congratulations! Your Unreal Synoptic Rigger is now on GitHub!"
echo ""
echo "Next steps:"
echo "1. Visit your repository: $REPO_URL"
echo "2. Add topics: unreal-engine, rigging, animation, 3d, character, control-rig"
echo "3. Consider adding screenshots to the README"
echo "4. Share with the Unreal Engine community!"



