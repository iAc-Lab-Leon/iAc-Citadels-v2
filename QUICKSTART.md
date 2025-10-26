# iAc Citadels v2.0 - Quick Start Guide

## 🚀 Installation (30 seconds)

```bash
cd iAc_Citadels_v2_Fresh_Install
chmod +x install.sh
./install.sh
```

## ✅ Verify Installation

```bash
./status.sh
```

Expected output:
```
============================================================
iAc Citadels v2.0 - System Status
============================================================

Citadel0_Master:
  Status: installed
  Port: 4000
  Role: orchestrator

Citadel1_Offline:
  Status: installed
  Port: 4001
  Role: storage_processing

Citadel2_Live:
  Status: installed
  Port: 4002
  Role: realtime_processing

============================================================
```

## 🎯 Launch System

```bash
./launch.sh
```

## 📊 Check Status

```bash
./status.sh
```

## 🛑 Stop System

```bash
./stop.sh
```

## 📁 Directory Structure

```
iAc_Citadels_v2_Fresh_Install/
├── install.sh          # Main installer
├── launch.sh           # Launch system
├── status.sh           # Check status
├── stop.sh             # Stop system
├── README.md           # Full documentation
├── QUICKSTART.md       # This file
├── modules/            # Processing modules (10 files)
├── config/             # Configuration files
├── scripts/            # Management scripts
└── data/               # Citadel data (created during install)
    ├── Citadel0_Master/
    ├── Citadel1_Offline/
    └── Citadel2_Live/
```

## 🔧 Common Tasks

### View Logs
```bash
tail -f data/Citadel0_Master/logs/*.log
```

### Check Module Status
```bash
ls -la data/Citadel0_Master/modules/
```

### View Configuration
```bash
cat data/Citadel0_Master/metadata.json
```

## 🐳 Container Deployment (Optional)

```bash
cd data/Citadel0_Master/docker
podman-compose up -d
```

## 🆘 Troubleshooting

### Installation fails
```bash
# Check dependencies
python3 --version  # Should be 3.8+
podman --version   # Optional

# View installation log
cat install.log
```

### System won't start
```bash
# Check status
./status.sh

# View logs
ls -la logs/
```

### Permission issues
```bash
# Fix permissions
chmod +x *.sh
chmod +x scripts/*.py
```

## 📚 Next Steps

1. **Read the full README**: `cat README.md`
2. **Explore modules**: `ls -la modules/`
3. **Check configurations**: `ls -la config/`
4. **View documentation**: `ls -la docs/`

## 🎉 You're Ready!

The iAc Citadels v2.0 system is now installed and ready to use.

For detailed documentation, see `README.md`
