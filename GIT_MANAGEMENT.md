# AI-Court Git Repository Management

## 🔄 **Repository Structure**

AI-Court is a unified repository that combines:
- **BrandX agents** → `agents/` directory
- **blockchAIn UI** → `web/` directory
- **AI-Court modifications** → Enhanced with ASI Alliance integration

## 🔗 **Remote Repositories**

```bash
# View all remotes
git remote -v

# Output:
# blockchAIn    https://github.com/RomarioKavin1/blockchAIn.git (fetch)
# blockchAIn    https://github.com/RomarioKavin1/blockchAIn.git (push)
# BrandX        https://github.com/SamFelix03/BrandX.git (fetch)
# BrandX        https://github.com/SamFelix03/BrandX.git (push)
```

## 📦 **Pulling Updates from Source Repositories**

### **Method 1: Using the Management Script**
```bash
# Pull from blockchAIn (UI updates)
./scripts/manage_repos.sh pull-blockchain

# Pull from BrandX (agent updates)
./scripts/manage_repos.sh pull-brandx

# Pull from both repositories
./scripts/manage_repos.sh pull-all

# Check status of all repositories
./scripts/manage_repos.sh status
```

### **Method 2: Manual Git Commands**
```bash
# Pull from blockchAIn
git fetch blockchAIn
git log --oneline blockchAIn/main -5

# Pull from BrandX
git fetch BrandX
git log --oneline BrandX/main -5

# Merge changes (if needed)
git merge blockchAIn/main
git merge BrandX/main
```

## ⚠️ **Important Notes**

### **Conflict Resolution**
When pulling updates, you may encounter conflicts because:
- **AI-Court has modified** the original code for ASI Alliance integration
- **Source repositories** may have updates that conflict with our changes

### **Files That May Conflict**
- `web/` directory (blockchAIn UI modifications)
- `agents/` directory (BrandX agent modifications)
- `agents/common/env.py` (our unified environment)
- `agents/common/metta_store.py` (our MeTTa store)
- `scripts/` directory (our management scripts)

### **Safe Merging Strategy**
1. **Always backup** your work before pulling
2. **Review changes** before merging
3. **Test thoroughly** after merging
4. **Keep our ASI Alliance modifications** intact

## 🔧 **Git Workflow**

### **Daily Development**
```bash
# Check for updates
./scripts/manage_repos.sh status

# Pull updates if needed
./scripts/manage_repos.sh pull-all

# Resolve any conflicts
git status
git diff

# Test your changes
./scripts/verify_asi_integration.sh
```

### **Before Major Changes**
```bash
# Create a backup branch
git checkout -b backup-$(date +%Y%m%d)

# Pull latest updates
./scripts/manage_repos.sh pull-all

# Resolve conflicts
git add .
git commit -m "Resolved merge conflicts"

# Test everything works
./scripts/run_agents.sh
```

## 📁 **Directory Structure**

```
ai-court/
├── .git/                    # Git repository
├── .gitignore              # Comprehensive ignore rules
├── agents/                  # BrandX agents + AI-Court modifications
│   ├── court/              # AI-Court specific agents
│   ├── common/             # Shared utilities (our additions)
│   ├── experimental/       # Original BrandX agents
│   └── ...
├── web/                    # blockchAIn UI + our modifications
│   ├── app/                # Next.js app
│   ├── components/         # React components
│   └── ...
├── scripts/                # Our management scripts
│   ├── run_agents.sh       # Start all agents
│   ├── manage_repos.sh     # Repository management
│   └── verify_asi_integration.sh
└── ...
```

## 🚀 **Quick Commands**

### **Check Repository Status**
```bash
./scripts/manage_repos.sh status
```

### **Pull All Updates**
```bash
./scripts/manage_repos.sh pull-all
```

### **View Recent Changes**
```bash
# From blockchAIn
git log --oneline blockchAIn/main -5

# From BrandX
git log --oneline BrandX/main -5

# From AI-Court
git log --oneline HEAD -5
```

### **Resolve Conflicts**
```bash
# Check for conflicts
git status

# View conflicts
git diff

# Resolve conflicts manually
# Edit conflicted files
# Add resolved files
git add .
git commit -m "Resolved merge conflicts"
```

## 🔍 **Troubleshooting**

### **Common Issues**

1. **Merge Conflicts**
   ```bash
   # View conflicts
   git status
   
   # Resolve manually
   # Edit files with <<<<<<< markers
   
   # Add resolved files
   git add .
   git commit -m "Resolved conflicts"
   ```

2. **Remote Not Found**
   ```bash
   # Re-add remotes
   git remote add blockchAIn https://github.com/RomarioKavin1/blockchAIn.git
   git remote add BrandX https://github.com/SamFelix03/BrandX.git
   ```

3. **Branch Issues**
   ```bash
   # Check current branch
   git branch --show-current
   
   # Switch to main
   git checkout main
   ```

## 📋 **Best Practices**

1. **Always test** after pulling updates
2. **Keep backups** of working versions
3. **Document changes** in commit messages
4. **Resolve conflicts** carefully
5. **Maintain ASI Alliance integration** intact

## 🎯 **Repository Goals**

- **Track updates** from both source repositories
- **Maintain ASI Alliance integration** 
- **Preserve our modifications** while staying current
- **Enable easy collaboration** and development
- **Keep the project** ready for hackathon submission

## 📞 **Support**

If you encounter issues:
1. Check the troubleshooting section above
2. Review git status and logs
3. Test with `./scripts/verify_asi_integration.sh`
4. Ensure ASI Alliance integration remains intact

---

**🎉 AI-Court is ready for development with full source tracking! 🎉**
