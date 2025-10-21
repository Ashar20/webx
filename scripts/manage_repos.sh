#!/usr/bin/env bash

# AI-Court Repository Management Script
# Helps pull updates from both blockchAIn and BrandX repositories

set -e

echo "🔄 AI-Court Repository Management"
echo "================================"

# Function to show help
show_help() {
    echo "Usage: $0 [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  pull-blockchain    Pull latest changes from blockchAIn repository"
    echo "  pull-brandx        Pull latest changes from BrandX repository"
    echo "  pull-all           Pull latest changes from both repositories"
    echo "  status             Show status of all remotes"
    echo "  help               Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 pull-blockchain"
    echo "  $0 pull-brandx"
    echo "  $0 pull-all"
    echo "  $0 status"
}

# Function to pull from blockchAIn
pull_blockchain() {
    echo "📦 Pulling latest changes from blockchAIn..."
    
    # Fetch latest changes
    git fetch blockchAIn
    
    # Show what's new
    echo "📋 Recent commits from blockchAIn:"
    git log --oneline blockchAIn/main -5
    
    echo ""
    echo "⚠️  Note: Manual merge may be required for web/ directory"
    echo "   Current web/ directory contains our AI-Court modifications"
    echo "   You may need to manually resolve conflicts"
}

# Function to pull from BrandX
pull_brandx() {
    echo "🤖 Pulling latest changes from BrandX..."
    
    # Fetch latest changes
    git fetch BrandX
    
    # Show what's new
    echo "📋 Recent commits from BrandX:"
    git log --oneline BrandX/main -5
    
    echo ""
    echo "⚠️  Note: Manual merge may be required for agents/ directory"
    echo "   Current agents/ directory contains our AI-Court modifications"
    echo "   You may need to manually resolve conflicts"
}

# Function to pull from both
pull_all() {
    echo "🔄 Pulling latest changes from both repositories..."
    pull_blockchain
    echo ""
    pull_brandx
}

# Function to show status
show_status() {
    echo "📊 Repository Status:"
    echo ""
    
    echo "🔗 Remote Repositories:"
    git remote -v
    echo ""
    
    echo "📋 Recent commits from blockchAIn:"
    git log --oneline blockchAIn/main -3 2>/dev/null || echo "   No commits found"
    echo ""
    
    echo "📋 Recent commits from BrandX:"
    git log --oneline BrandX/main -3 2>/dev/null || echo "   No commits found"
    echo ""
    
    echo "📋 Recent commits from AI-Court:"
    git log --oneline HEAD -3
    echo ""
    
    echo "📁 Current branch: $(git branch --show-current)"
    echo "📊 Working directory status:"
    git status --short
}

# Main script logic
case "${1:-help}" in
    "pull-blockchain")
        pull_blockchain
        ;;
    "pull-brandx")
        pull_brandx
        ;;
    "pull-all")
        pull_all
        ;;
    "status")
        show_status
        ;;
    "help"|"--help"|"-h")
        show_help
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo ""
        show_help
        exit 1
        ;;
esac

echo ""
echo "✅ Operation completed!"
echo ""
echo "💡 Tips:"
echo "   - Use 'git status' to check for conflicts after pulling"
echo "   - Use 'git diff' to see what changed"
echo "   - Use 'git merge' to merge changes if needed"
echo "   - Always test your changes after merging"
