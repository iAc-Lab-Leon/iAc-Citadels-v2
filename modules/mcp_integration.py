#!/usr/bin/env python3
"""
MCP (Model Context Protocol) Integration for iAc Citadels
Author: iAc-Lab-Leon
Description: Integrate MCP services for enhanced AI capabilities across all Citadels
"""

import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional

class MCPIntegration:
    """MCP (Model Context Protocol) integration module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.mcp_dir = os.path.join(citadel_path, 'external_sources', 'mcp')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.mcp_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        self.mcp_servers = []
        self.load_mcp_config()
    
    def load_mcp_config(self):
        """Load MCP server configurations"""
        try:
            config_file = os.path.join(self.mcp_dir, 'mcp_servers.json')
            if os.path.exists(config_file):
                with open(config_file, 'r', encoding='utf-8') as f:
                    self.mcp_servers = json.load(f)
        except Exception as e:
            self._log_error(f"MCP config load error: {e}")
    
    def add_mcp_server(self, name: str, endpoint: str, capabilities: List[str]) -> bool:
        """Add a new MCP server configuration"""
        try:
            server_config = {
                'name': name,
                'endpoint': endpoint,
                'capabilities': capabilities,
                'status': 'active',
                'added_at': datetime.utcnow().isoformat()
            }
            self.mcp_servers.append(server_config)
            self.save_mcp_config()
            return True
        except Exception as e:
            self._log_error(f"MCP server add error: {e}")
            return False
    
    def save_mcp_config(self):
        """Save MCP server configurations"""
        try:
            config_file = os.path.join(self.mcp_dir, 'mcp_servers.json')
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(self.mcp_servers, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self._log_error(f"MCP config save error: {e}")
    
    def get_available_servers(self) -> List[Dict[str, Any]]:
        """Get list of available MCP servers"""
        return self.mcp_servers
    
    def test_server_connection(self, server_name: str) -> bool:
        """Test connection to MCP server"""
        try:
            server = next((s for s in self.mcp_servers if s['name'] == server_name), None)
            if server:
                response = requests.get(server['endpoint'], timeout=10)
                return response.status_code == 200
            return False
        except Exception as e:
            self._log_error(f"MCP server test error: {e}")
            return False
    
    def send_mcp_request(self, server_name: str, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """Send request to MCP server"""
        try:
            server = next((s for s in self.mcp_servers if s['name'] == server_name), None)
            if server:
                response = requests.post(
                    server['endpoint'],
                    json=request_data,
                    timeout=30
                )
                if response.status_code == 200:
                    return response.json()
                else:
                    self._log_error(f"MCP request failed: {response.status_code}")
            return {}
        except Exception as e:
            self._log_error(f"MCP request error: {e}")
            return {}
    
    def sync_mcp_data(self, source_citadel: str) -> bool:
        """Sync MCP data from source citadel"""
        try:
            source_mcp_dir = os.path.join(source_citadel, 'external_sources', 'mcp')
            if os.path.exists(source_mcp_dir):
                for file in os.listdir(source_mcp_dir):
                    if file.endswith('.json'):
                        src_file = os.path.join(source_mcp_dir, file)
                        dst_file = os.path.join(self.mcp_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"MCP sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'mcp_integration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
