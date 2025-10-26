#!/usr/bin/env python3
"""
Enhanced Orchestration System for iAc Citadels
Author: iAc-Lab-Leon
Description: Advanced orchestration system for Citadel0 Master, Citadel1 Offline, Citadel2 Live
"""

import os
import json
import shutil
import sqlite3
from datetime import datetime
from typing import Dict, List, Any, Optional
import subprocess

# Import all the new modules
from xml_processor import XMLProcessor
from csv_processor import CSVProcessor
from rss_processor import RSSProcessor
from huggingface_integration import HuggingFaceIntegration
from github_integration import GitHubIntegration
from openrouter_integration import OpenRouterIntegration
from mcp_integration import MCPIntegration
from file_processor import FileProcessor
from apollo_graphql_enhanced import ApolloGraphQLEnhanced

class EnhancedOrchestration:
    """Enhanced orchestration system for all Citadels"""
    
    def __init__(self, base_path: str):
        self.base_path = base_path
        self.c0_path = os.path.join(base_path, 'Citadel0_Master')
        self.c1_path = os.path.join(base_path, 'Citadel1_Offline')
        self.c2_path = os.path.join(base_path, 'Citadel2_Live')
        self.log_dir = os.path.join(self.c0_path, 'logs')
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Initialize processors for each citadel
        self.c0_processors = self._initialize_processors(self.c0_path)
        self.c1_processors = self._initialize_processors(self.c1_path)
        self.c2_processors = self._initialize_processors(self.c2_path)
    
    def _initialize_processors(self, citadel_path: str) -> Dict[str, Any]:
        """Initialize all processors for a citadel"""
        return {
            'xml': XMLProcessor(citadel_path),
            'csv': CSVProcessor(citadel_path),
            'rss': RSSProcessor(citadel_path),
            'huggingface': HuggingFaceIntegration(citadel_path),
            'github': GitHubIntegration(citadel_path),
            'openrouter': OpenRouterIntegration(citadel_path),
            'mcp': MCPIntegration(citadel_path),
            'file': FileProcessor(citadel_path),
            'apollo': ApolloGraphQLEnhanced(citadel_path)
        }
    
    def orchestrate_full_sync(self) -> Dict[str, Any]:
        """Orchestrate full synchronization between all Citadels"""
        sync_results = {
            'timestamp': datetime.utcnow().isoformat(),
            'citadel0_updates': [],
            'citadel1_updates': [],
            'citadel2_updates': [],
            'errors': []
        }
        
        try:
            # Step 1: Update Citadel0 from Citadel1 and Citadel2
            self._log_info("Starting Citadel0 Master update from Citadel1 & Citadel2")
            c0_updates = self._update_citadel0_from_sources()
            sync_results['citadel0_updates'] = c0_updates
            
            # Step 2: Sync Citadel0 to Citadel1 (Offline)
            self._log_info("Syncing Citadel0 to Citadel1 Offline")
            c1_updates = self._sync_citadel0_to_citadel1()
            sync_results['citadel1_updates'] = c1_updates
            
            # Step 3: Sync Citadel0 to Citadel2 (Live)
            self._log_info("Syncing Citadel0 to Citadel2 Live")
            c2_updates = self._sync_citadel0_to_citadel2()
            sync_results['citadel2_updates'] = c2_updates
            
            # Step 4: Activate modules M on Citadel2
            self._log_info("Activating modules M on Citadel2 Live")
            self._activate_modules_m_citadel2()
            
            # Step 5: Deploy Apollo GraphQL on all Citadels
            self._log_info("Deploying Apollo GraphQL on all Citadels")
            self._deploy_apollo_all_citadels()
            
            self._log_info("Full orchestration completed successfully")
            
        except Exception as e:
            error_msg = f"Orchestration error: {e}"
            self._log_error(error_msg)
            sync_results['errors'].append(error_msg)
        
        return sync_results
    
    def _update_citadel0_from_sources(self) -> List[str]:
        """Update Citadel0 Master from Citadel1 and Citadel2"""
        updates = []
        
        try:
            # Sync all processor data from C1 and C2 to C0
            for processor_name, processor in self.c0_processors.items():
                if hasattr(processor, 'sync_xml_data'):
                    if processor.sync_xml_data(self.c1_path):
                        updates.append(f"XML data synced from C1")
                    if processor.sync_xml_data(self.c2_path):
                        updates.append(f"XML data synced from C2")
                
                if hasattr(processor, 'sync_csv_data'):
                    if processor.sync_csv_data(self.c1_path):
                        updates.append(f"CSV data synced from C1")
                    if processor.sync_csv_data(self.c2_path):
                        updates.append(f"CSV data synced from C2")
                
                if hasattr(processor, 'sync_rss_feeds'):
                    if processor.sync_rss_feeds(self.c1_path):
                        updates.append(f"RSS feeds synced from C1")
                    if processor.sync_rss_feeds(self.c2_path):
                        updates.append(f"RSS feeds synced from C2")
                
                if hasattr(processor, 'sync_hf_data'):
                    if processor.sync_hf_data(self.c1_path):
                        updates.append(f"HuggingFace data synced from C1")
                    if processor.sync_hf_data(self.c2_path):
                        updates.append(f"HuggingFace data synced from C2")
                
                if hasattr(processor, 'sync_github_data'):
                    if processor.sync_github_data(self.c1_path):
                        updates.append(f"GitHub data synced from C1")
                    if processor.sync_github_data(self.c2_path):
                        updates.append(f"GitHub data synced from C2")
                
                if hasattr(processor, 'sync_openrouter_data'):
                    if processor.sync_openrouter_data(self.c1_path):
                        updates.append(f"OpenRouter data synced from C1")
                    if processor.sync_openrouter_data(self.c2_path):
                        updates.append(f"OpenRouter data synced from C2")
                
                if hasattr(processor, 'sync_mcp_data'):
                    if processor.sync_mcp_data(self.c1_path):
                        updates.append(f"MCP data synced from C1")
                    if processor.sync_mcp_data(self.c2_path):
                        updates.append(f"MCP data synced from C2")
                
                if hasattr(processor, 'sync_files'):
                    if processor.sync_files(self.c1_path):
                        updates.append(f"Files synced from C1")
                    if processor.sync_files(self.c2_path):
                        updates.append(f"Files synced from C2")
            
            # Update metadata
            self._update_citadel_metadata(self.c0_path, 'updated_from_sources')
            updates.append("Citadel0 metadata updated")
            
        except Exception as e:
            self._log_error(f"Citadel0 update error: {e}")
        
        return updates
    
    def _sync_citadel0_to_citadel1(self) -> List[str]:
        """Sync Citadel0 Master to Citadel1 Offline"""
        updates = []
        
        try:
            # Sync all data from C0 to C1
            for processor_name, processor in self.c1_processors.items():
                if hasattr(processor, 'sync_xml_data'):
                    if processor.sync_xml_data(self.c0_path):
                        updates.append(f"XML data synced to C1")
                
                if hasattr(processor, 'sync_csv_data'):
                    if processor.sync_csv_data(self.c0_path):
                        updates.append(f"CSV data synced to C1")
                
                if hasattr(processor, 'sync_rss_feeds'):
                    if processor.sync_rss_feeds(self.c0_path):
                        updates.append(f"RSS feeds synced to C1")
                
                if hasattr(processor, 'sync_hf_data'):
                    if processor.sync_hf_data(self.c0_path):
                        updates.append(f"HuggingFace data synced to C1")
                
                if hasattr(processor, 'sync_github_data'):
                    if processor.sync_github_data(self.c0_path):
                        updates.append(f"GitHub data synced to C1")
                
                if hasattr(processor, 'sync_openrouter_data'):
                    if processor.sync_openrouter_data(self.c0_path):
                        updates.append(f"OpenRouter data synced to C1")
                
                if hasattr(processor, 'sync_mcp_data'):
                    if processor.sync_mcp_data(self.c0_path):
                        updates.append(f"MCP data synced to C1")
                
                if hasattr(processor, 'sync_files'):
                    if processor.sync_files(self.c0_path):
                        updates.append(f"Files synced to C1")
            
            # Update metadata
            self._update_citadel_metadata(self.c1_path, 'synced_from_citadel0')
            updates.append("Citadel1 metadata updated")
            
        except Exception as e:
            self._log_error(f"Citadel1 sync error: {e}")
        
        return updates
    
    def _sync_citadel0_to_citadel2(self) -> List[str]:
        """Sync Citadel0 Master to Citadel2 Live"""
        updates = []
        
        try:
            # Sync all data from C0 to C2
            for processor_name, processor in self.c2_processors.items():
                if hasattr(processor, 'sync_xml_data'):
                    if processor.sync_xml_data(self.c0_path):
                        updates.append(f"XML data synced to C2")
                
                if hasattr(processor, 'sync_csv_data'):
                    if processor.sync_csv_data(self.c0_path):
                        updates.append(f"CSV data synced to C2")
                
                if hasattr(processor, 'sync_rss_feeds'):
                    if processor.sync_rss_feeds(self.c0_path):
                        updates.append(f"RSS feeds synced to C2")
                
                if hasattr(processor, 'sync_hf_data'):
                    if processor.sync_hf_data(self.c0_path):
                        updates.append(f"HuggingFace data synced to C2")
                
                if hasattr(processor, 'sync_github_data'):
                    if processor.sync_github_data(self.c0_path):
                        updates.append(f"GitHub data synced to C2")
                
                if hasattr(processor, 'sync_openrouter_data'):
                    if processor.sync_openrouter_data(self.c0_path):
                        updates.append(f"OpenRouter data synced to C2")
                
                if hasattr(processor, 'sync_mcp_data'):
                    if processor.sync_mcp_data(self.c0_path):
                        updates.append(f"MCP data synced to C2")
                
                if hasattr(processor, 'sync_files'):
                    if processor.sync_files(self.c0_path):
                        updates.append(f"Files synced to C2")
            
            # Update metadata
            self._update_citadel_metadata(self.c2_path, 'synced_from_citadel0')
            updates.append("Citadel2 metadata updated")
            
        except Exception as e:
            self._log_error(f"Citadel2 sync error: {e}")
        
        return updates
    
    def _activate_modules_m_citadel2(self):
        """Activate modules M (HSL, BU, LEON) on Citadel2 Live"""
        try:
            modules_m_dir = os.path.join(self.c2_path, 'modules_M')
            os.makedirs(modules_m_dir, exist_ok=True)
            
            # Create module activation files
            modules = ['HSL', 'BU', 'LEON']
            for module in modules:
                module_file = os.path.join(modules_m_dir, f'{module}_active.json')
                module_data = {
                    'name': module,
                    'status': 'active',
                    'activated_at': datetime.utcnow().isoformat(),
                    'capabilities': self._get_module_capabilities(module)
                }
                with open(module_file, 'w', encoding='utf-8') as f:
                    json.dump(module_data, f, indent=2, ensure_ascii=False)
            
            self._log_info("Modules M activated on Citadel2 Live")
            
        except Exception as e:
            self._log_error(f"Module M activation error: {e}")
    
    def _get_module_capabilities(self, module_name: str) -> List[str]:
        """Get capabilities for a specific module"""
        capabilities = {
            'HSL': ['data_processing', 'analytics', 'visualization'],
            'BU': ['business_logic', 'workflow', 'automation'],
            'LEON': ['ai_integration', 'learning', 'adaptation']
        }
        return capabilities.get(module_name, [])
    
    def _deploy_apollo_all_citadels(self):
        """Deploy Apollo GraphQL on all Citadels"""
        try:
            for citadel_path, processors in [
                (self.c0_path, self.c0_processors),
                (self.c1_path, self.c1_processors),
                (self.c2_path, self.c2_processors)
            ]:
                apollo_processor = processors['apollo']
                # Create Apollo schema and server files
                apollo_processor.create_apollo_schema()
                apollo_processor.create_apollo_server()
                apollo_processor.create_podman_compose()
                
                # Deploy with Podman
                apollo_processor.deploy_with_podman()
            
            self._log_info("Apollo GraphQL deployed on all Citadels")
            
        except Exception as e:
            self._log_error(f"Apollo deployment error: {e}")
    
    def _update_citadel_metadata(self, citadel_path: str, update_type: str):
        """Update citadel metadata"""
        try:
            metadata_file = os.path.join(citadel_path, 'metadata.json')
            if os.path.exists(metadata_file):
                with open(metadata_file, 'r', encoding='utf-8') as f:
                    metadata = json.load(f)
            else:
                metadata = {}
            
            metadata['lastSync'] = datetime.utcnow().isoformat()
            metadata['updateType'] = update_type
            metadata['status'] = 'active'
            
            with open(metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            self._log_error(f"Metadata update error: {e}")
    
    def _log_info(self, message: str):
        """Log info message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'orchestration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] INFO: {message}\n")
        print(f"[{timestamp}] INFO: {message}")
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'orchestration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
        print(f"[{timestamp}] ERROR: {message}")
