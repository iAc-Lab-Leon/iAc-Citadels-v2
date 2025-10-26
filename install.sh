#!/bin/bash
# =========================================
# iAc Citadels v2.0 - Fresh Installation
# Complete automated installation script
# =========================================

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
INSTALL_DIR="$(pwd)"
DATA_DIR="$INSTALL_DIR/data"
CONFIG_DIR="$INSTALL_DIR/config"
MODULES_DIR="$INSTALL_DIR/modules"
LOG_FILE="$INSTALL_DIR/install.log"

# Logging function
log() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1" | tee -a "$LOG_FILE"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1" | tee -a "$LOG_FILE"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1" | tee -a "$LOG_FILE"
}

info() {
    echo -e "${BLUE}[INFO]${NC} $1" | tee -a "$LOG_FILE"
}

# Banner
show_banner() {
    echo ""
    echo "============================================================"
    echo "  iAc Citadels v2.0 - Fresh Installation"
    echo "============================================================"
    echo "  Multi-Citadel Data Processing & AI Integration System"
    echo "  Author: iAc-Lab-Leon"
    echo "  Version: 2.0.0"
    echo "============================================================"
    echo ""
}

# Check dependencies
check_dependencies() {
    log "Checking system dependencies..."
    
    local missing_deps=()
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        missing_deps+=("python3")
    else
        info "Python3: $(python3 --version)"
    fi
    
    # Check Podman (optional)
    if ! command -v podman &> /dev/null; then
        warning "Podman not found (optional for containers)"
    else
        info "Podman: $(podman --version)"
    fi
    
    # Check rsync
    if ! command -v rsync &> /dev/null; then
        missing_deps+=("rsync")
    fi
    
    if [ ${#missing_deps[@]} -gt 0 ]; then
        error "Missing dependencies: ${missing_deps[*]}"
        info "Install with: sudo apt install ${missing_deps[*]}"
        return 1
    fi
    
    log "All required dependencies found"
    return 0
}

# Install Python packages
install_python_packages() {
    log "Installing Python packages..."
    
    # Try system packages first
    if command -v apt &> /dev/null; then
        info "Installing via apt..."
        sudo apt update -qq
        sudo apt install -y python3-pandas python3-requests python3-yaml 2>&1 | tee -a "$LOG_FILE"
    fi
    
    log "Python packages installed"
}

# Create directory structure
create_directories() {
    log "Creating directory structure..."
    
    # Create base directories
    mkdir -p "$DATA_DIR"
    mkdir -p "$CONFIG_DIR"
    mkdir -p "$MODULES_DIR"
    mkdir -p "$INSTALL_DIR/docs"
    mkdir -p "$INSTALL_DIR/logs"
    
    # Create citadel directories
    local citadels=("Citadel0_Master" "Citadel1_Offline" "Citadel2_Live")
    
    for citadel in "${citadels[@]}"; do
        local citadel_dir="$DATA_DIR/$citadel"
        
        info "Creating $citadel structure..."
        
        # Main directories
        mkdir -p "$citadel_dir"/{files,logs,modules,external_sources,apollo,docker,gateway,config}
        
        # File type subdirectories
        mkdir -p "$citadel_dir/files"/{xml,csv,rss,pdf,txt,yaml,docx,images,archives}
        
        # External source subdirectories
        mkdir -p "$citadel_dir/external_sources"/{huggingface,github,openrouter,mcp}
    done
    
    log "Directory structure created"
}

# Create configuration files
create_configurations() {
    log "Creating configuration files..."
    
    # Create citadel metadata
    create_citadel_metadata "Citadel0_Master" "master" "orchestrator" 4000
    create_citadel_metadata "Citadel1_Offline" "offline" "storage_processing" 4001
    create_citadel_metadata "Citadel2_Live" "live" "realtime_processing" 4002
    
    log "Configuration files created"
}

# Create citadel metadata
create_citadel_metadata() {
    local name=$1
    local type=$2
    local role=$3
    local port=$4
    
    local metadata_file="$DATA_DIR/$name/metadata.json"
    
    cat > "$metadata_file" << EOF
{
  "name": "$name",
  "type": "$type",
  "role": "$role",
  "port": $port,
  "version": "2.0.0",
  "created_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "status": "installed",
  "capabilities": [
    "xml_processing",
    "csv_processing",
    "rss_feeds",
    "file_processing"
  ],
  "modules": {
    "HSL": {"enabled": true, "status": "ready"},
    "BU": {"enabled": true, "status": "ready"},
    "LEON": {"enabled": true, "status": "ready"}
  },
  "external_sources": {
    "huggingface": {"enabled": true, "status": "configured"},
    "github": {"enabled": true, "status": "configured"},
    "openrouter": {"enabled": true, "status": "configured"},
    "mcp": {"enabled": true, "status": "configured"}
  }
}
EOF
    
    info "Created metadata for $name"
}

# Deploy modules
deploy_modules() {
    log "Deploying modules..."
    
    if [ -d "$MODULES_DIR" ] && [ "$(ls -A $MODULES_DIR)" ]; then
        local citadels=("Citadel0_Master" "Citadel1_Offline" "Citadel2_Live")
        
        for citadel in "${citadels[@]}"; do
            local target_dir="$DATA_DIR/$citadel/modules"
            
            info "Deploying modules to $citadel..."
            cp -r "$MODULES_DIR"/*.py "$target_dir/" 2>/dev/null || true
            chmod +x "$target_dir"/*.py 2>/dev/null || true
        done
        
        log "Modules deployed"
    else
        warning "No modules found in $MODULES_DIR"
    fi
}

# Create container configurations
create_container_configs() {
    log "Creating container configurations..."
    
    create_compose_file "Citadel0_Master" "master"
    create_compose_file "Citadel1_Offline" "offline"
    create_compose_file "Citadel2_Live" "live"
    
    log "Container configurations created"
}

# Create docker-compose file
create_compose_file() {
    local citadel=$1
    local type=$2
    local compose_file="$DATA_DIR/$citadel/docker/podman-compose.yaml"
    
    cat > "$compose_file" << 'EOF'
version: '3.8'

services:
  file-processor:
    image: python:3.9-alpine
    container_name: iac-file-processor-TYPE
    working_dir: /app
    volumes:
      - ../files:/app/files:Z
      - ../logs:/app/logs:Z
    command: >
      sh -c "
        pip install pandas requests pyyaml &&
        python -m file_processor
      "
    environment:
      - CITADEL_TYPE=TYPE
    restart: unless-stopped
    networks:
      - iac-citadel-network

networks:
  iac-citadel-network:
    driver: bridge
EOF
    
    # Replace TYPE placeholder
    sed -i "s/TYPE/$type/g" "$compose_file"
    
    info "Created compose file for $citadel"
}

# Create helper scripts
create_helper_scripts() {
    log "Creating helper scripts..."
    
    # Launch script
    cat > "$INSTALL_DIR/launch.sh" << 'EOF'
#!/bin/bash
echo "🚀 Launching iAc Citadels v2.0..."
python3 "$(dirname "$0")/scripts/launch.py"
EOF
    chmod +x "$INSTALL_DIR/launch.sh"
    
    # Status script
    cat > "$INSTALL_DIR/status.sh" << 'EOF'
#!/bin/bash
python3 "$(dirname "$0")/scripts/status.py"
EOF
    chmod +x "$INSTALL_DIR/status.sh"
    
    # Stop script
    cat > "$INSTALL_DIR/stop.sh" << 'EOF'
#!/bin/bash
echo "🛑 Stopping iAc Citadels v2.0..."
python3 "$(dirname "$0")/scripts/stop.py"
EOF
    chmod +x "$INSTALL_DIR/stop.sh"
    
    log "Helper scripts created"
}

# Create Python management scripts
create_python_scripts() {
    log "Creating Python management scripts..."
    
    mkdir -p "$INSTALL_DIR/scripts"
    
    # Create status script
    cat > "$INSTALL_DIR/scripts/status.py" << 'EOFPYTHON'
#!/usr/bin/env python3
import json
from pathlib import Path

data_dir = Path(__file__).parent.parent / 'data'
citadels = ['Citadel0_Master', 'Citadel1_Offline', 'Citadel2_Live']

print("\n" + "="*60)
print("iAc Citadels v2.0 - System Status")
print("="*60)

for citadel in citadels:
    metadata_file = data_dir / citadel / 'metadata.json'
    if metadata_file.exists():
        with open(metadata_file) as f:
            meta = json.load(f)
        print(f"\n{citadel}:")
        print(f"  Status: {meta.get('status', 'unknown')}")
        print(f"  Port: {meta.get('port', 'N/A')}")
        print(f"  Role: {meta.get('role', 'N/A')}")

print("\n" + "="*60 + "\n")
EOFPYTHON
    
    chmod +x "$INSTALL_DIR/scripts/status.py"
    
    log "Python scripts created"
}

# Installation summary
show_summary() {
    echo ""
    echo "============================================================"
    echo "  Installation Complete!"
    echo "============================================================"
    echo ""
    echo "📁 Installation Directory: $INSTALL_DIR"
    echo "📊 Data Directory: $DATA_DIR"
    echo ""
    echo "🏰 Citadels Installed:"
    echo "  • Citadel0 Master (Port 4000) - Orchestrator"
    echo "  • Citadel1 Offline (Port 4001) - Storage & Processing"
    echo "  • Citadel2 Live (Port 4002) - Real-time Processing"
    echo ""
    echo "📝 Next Steps:"
    echo "  1. Check status:  ./status.sh"
    echo "  2. Launch system: ./launch.sh"
    echo "  3. View logs:     tail -f logs/*.log"
    echo ""
    echo "📚 Documentation: ./README.md"
    echo "============================================================"
    echo ""
}

# Main installation
main() {
    show_banner
    
    # Start installation
    log "Starting iAc Citadels v2.0 installation..."
    
    # Run installation steps
    check_dependencies || exit 1
    install_python_packages
    create_directories
    create_configurations
    deploy_modules
    create_container_configs
    create_helper_scripts
    create_python_scripts
    
    # Complete
    log "Installation completed successfully!"
    show_summary
}

# Run main
main "$@"
