#!/usr/bin/env python3
"""
HuggingFace Dataset Integration for iAc Citadels
Author: iAc-Lab-Leon
Description: Integrate HuggingFace datasets and models for all Citadels
"""

import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional
import sqlite3

class HuggingFaceIntegration:
    """HuggingFace dataset and model integration module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.hf_dir = os.path.join(citadel_path, 'external_sources', 'huggingface')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.hf_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        self.api_base = "https://huggingface.co/api"
        self.user = "iAc-Lab-Leon"
    
    def search_datasets(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search HuggingFace datasets"""
        try:
            url = f"{self.api_base}/datasets"
            params = {
                'search': query,
                'limit': limit,
                'sort': 'downloads',
                'direction': 'desc'
            }
            response = requests.get(url, params=params, timeout=30)
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            self._log_error(f"Dataset search error: {e}")
            return []
    
    def get_dataset_info(self, dataset_name: str) -> Dict[str, Any]:
        """Get detailed information about a dataset"""
        try:
            url = f"{self.api_base}/datasets/{dataset_name}"
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                return response.json()
            return {}
        except Exception as e:
            self._log_error(f"Dataset info error: {e}")
            return {}
    
    def download_dataset_metadata(self, dataset_name: str) -> bool:
        """Download dataset metadata and save locally"""
        try:
            dataset_info = self.get_dataset_info(dataset_name)
            if dataset_info:
                output_file = os.path.join(self.hf_dir, f"{dataset_name.replace('/', '_')}_metadata.json")
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(dataset_info, f, indent=2, ensure_ascii=False)
                return True
        except Exception as e:
            self._log_error(f"Dataset metadata download error: {e}")
        return False
    
    def search_models(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search HuggingFace models"""
        try:
            url = f"{self.api_base}/models"
            params = {
                'search': query,
                'limit': limit,
                'sort': 'downloads',
                'direction': 'desc'
            }
            response = requests.get(url, params=params, timeout=30)
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            self._log_error(f"Model search error: {e}")
            return []
    
    def get_model_info(self, model_name: str) -> Dict[str, Any]:
        """Get detailed information about a model"""
        try:
            url = f"{self.api_base}/models/{model_name}"
            response = requests.get(url, timeout=30)
            if response.status_code == 200:
                return response.json()
            return {}
        except Exception as e:
            self._log_error(f"Model info error: {e}")
            return {}
    
    def sync_hf_data(self, source_citadel: str) -> bool:
        """Sync HuggingFace data from source citadel"""
        try:
            source_hf_dir = os.path.join(source_citadel, 'external_sources', 'huggingface')
            if os.path.exists(source_hf_dir):
                for file in os.listdir(source_hf_dir):
                    if file.endswith('.json'):
                        src_file = os.path.join(source_hf_dir, file)
                        dst_file = os.path.join(self.hf_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"HuggingFace sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'huggingface_integration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
