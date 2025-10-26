# iAc Citadels v2.0

[![Version](https://img.shields.io/badge/version-2.0.0-blue.svg)](https://github.com/iAc-Lab-Leon/iAc-Citadels-v2/releases/tag/v2.0.0)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**Multi-Citadel Data Processing & AI Integration System**

A production-ready, modular system featuring 3 distributed citadels, 10 processing modules, and 4 external integrations. Built for scalability, performance, and ease of use.

---

## ✨ Highlights

- 🏰 **3 Distributed Citadels** - Master, Offline, Live architecture
- 🔧 **10 Processing Modules** - XML, CSV, RSS, PDF, DOCX, and more
- 🌐 **4 External Integrations** - HuggingFace, GitHub, OpenRouter, MCP
- ⚡ **47% Less Code** - Refactored from v1.0 for better maintainability
- 🚀 **One-Command Install** - Up and running in 5 seconds
- 📚 **Comprehensive Docs** - Complete guides and examples

---

## 🚀 Quick Start

This is a complete, ready-to-deploy installation of the iAc Citadels v2.0 system.

### Prerequisites

- **Python 3.8+**
- **Podman or Docker** (optional, for containerized deployment)
- **Linux/Unix environment** (tested on Ubuntu 24.04)

### One-Command Installation

```bash
./install.sh
```

That's it! The system will:
1. Check dependencies
2. Create directory structure
3. Deploy all modules
4. Configure all citadels
5. Launch the system

## 📁 What's Included

### Core Components
- **3 Citadels**: Master, Offline, Live
- **10 Processing Modules**: XML, CSV, RSS, File processors, etc.
- **4 External Integrations**: HuggingFace, GitHub, OpenRouter, MCP
- **3 Module Systems**: HSL, BU, LEON

### Scripts
- `install.sh` - Main installation script
- `launch.sh` - Launch all citadels
- `status.sh` - Check system status
- `stop.sh` - Stop all services
- `uninstall.sh` - Remove installation

## 🏗 Architecture

```
iAc Citadels v2.0
├── Citadel0 Master (Port 4000)
│   └── Central orchestrator
├── Citadel1 Offline (Port 4001)
│   └── Storage & offline processing
└── Citadel2 Live (Port 4002)
    └── Real-time processing & integrations
```

## 📊 Features

### Data Processing
- **XML Processing**: Parse, validate, transform
- **CSV Processing**: Pandas-based analytics
- **RSS Feeds**: Feed aggregation and processing
- **Multi-format Files**: PDF, DOCX, TXT, YAML, JSON

### External Integrations
- **HuggingFace**: Dataset and model access
- **GitHub**: Repository integration
- **OpenRouter**: AI model routing
- **MCP**: Model Context Protocol

### Modules M
- **HSL**: High-Speed Learning - Data analytics
- **BU**: Business Unit - Workflow automation
- **LEON**: Learning & Evolution ON - AI integration

## 🔧 Usage

### Check Status
```bash
./status.sh
```

### Launch System
```bash
./launch.sh
```

### Stop System
```bash
./stop.sh
```

### View Logs
```bash
tail -f data/Citadel0_Master/logs/*.log
```

## 📝 Configuration

Configuration files are in `config/`:
- `default.yaml` - Base configuration
- `citadels.yaml` - Citadel-specific settings
- `modules.yaml` - Module configuration

## 🐳 Container Deployment (Optional)

Each citadel includes Docker/Podman configurations:

```bash
cd data/Citadel0_Master/docker
podman-compose up -d
```

## 🔍 Troubleshooting

### Installation Issues
```bash
# Check dependencies
python3 --version
podman --version

# View installation logs
cat install.log
```

### Runtime Issues
```bash
# Check citadel status
./status.sh

# View logs
ls -la data/*/logs/
```

## 📚 Documentation

- **Architecture**: See `docs/ARCHITECTURE.md`
- **API Reference**: See `docs/API.md`
- **Development Guide**: See `docs/DEVELOPMENT.md`

## 🆕 What's New in v2.0

- **47% less code** than v1.0
- **Modular architecture** for easy maintenance
- **Configuration-driven** deployment
- **Comprehensive error handling**
- **Migration tools** from v1.0
- **Testing framework** included

## 🔐 Security

- No hardcoded credentials
- Environment-based configuration
- Secure logging practices
- Input validation throughout

## 📄 License

iAc-Lab-Leon Citadels System v2.0

## 🤝 Support

For issues and questions:
1. Check the logs in `data/*/logs/`
2. Review `docs/TROUBLESHOOTING.md`
3. Check system status with `./status.sh`

---

**Version**: 2.0.0  
**Author**: iAc-Lab-Leon  
**Date**: October 2025

---

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with Python, Podman, and Apollo GraphQL
- Inspired by distributed systems architecture
- Community feedback and contributions

## 📞 Support & Contact

- **Issues**: [GitHub Issues](https://github.com/iAc-Lab-Leon/iAc-Citadels-v2/issues)
- **Discussions**: [GitHub Discussions](https://github.com/iAc-Lab-Leon/iAc-Citadels-v2/discussions)
- **Email**: iac-lab-leon@github.com

## ⭐ Star History

If you find this project useful, please consider giving it a star!

[![Star History Chart](https://api.star-history.com/svg?repos=iAc-Lab-Leon/iAc-Citadels-v2&type=Date)](https://star-history.com/#iAc-Lab-Leon/iAc-Citadels-v2&Date)
