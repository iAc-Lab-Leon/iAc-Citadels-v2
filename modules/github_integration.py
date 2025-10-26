#!/usr/bin/env python3
"""
GitHub Integration for iAc Citadels
Author: iAc-Lab-Leon
Description: Integrate GitHub repositories and services for all Citadels
"""

import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional

class GitHubIntegration:
    """GitHub repository and service integration module"""
    
    def __init__(self, citadel_path: str, github_token: Optional[str] = None):
        self.citadel_path = citadel_path
        self.github_dir = os.path.join(citadel_path, 'external_sources', 'github')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.github_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        self.api_base = "https://api.github.com"
        self.user = "iAc-Lab-Leon"
        self.headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'iAc-Citadels'
        }
        if github_token:
            self.headers['Authorization'] = f'token {github_token}'
    
    def get_user_repos(self, username: str = None) -> List[Dict[str, Any]]:
        """Get repositories for a user"""
        try:
            user = username or self.user
            url = f"{self.api_base}/users/{user}/repos"
            response = requests.get(url, headers=self.headers, timeout=30)
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            self._log_error(f"GitHub repos error: {e}")
            return []
    
    def search_repositories(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Search GitHub repositories"""
        try:
            url = f"{self.api_base}/search/repositories"
            params = {
                'q': query,
                'sort': 'stars',
                'order': 'desc',
                'per_page': limit
            }
            response = requests.get(url, headers=self.headers, params=params, timeout=30)
            if response.status_code == 200:
                return response.json().get('items', [])
            return []
        except Exception as e:
            self._log_error(f"GitHub search error: {e}")
            return []
    
    def get_repo_info(self, owner: str, repo: str) -> Dict[str, Any]:
        """Get detailed information about a repository"""
        try:
            url = f"{self.api_base}/repos/{owner}/{repo}"
            response = requests.get(url, headers=self.headers, timeout=30)
            if response.status_code == 200:
                return response.json()
            return {}
        except Exception as e:
            self._log_error(f"GitHub repo info error: {e}")
            return {}
    
    def get_repo_commits(self, owner: str, repo: str, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent commits for a repository"""
        try:
            url = f"{self.api_base}/repos/{owner}/{repo}/commits"
            params = {'per_page': limit}
            response = requests.get(url, headers=self.headers, params=params, timeout=30)
            if response.status_code == 200:
                return response.json()
            return []
        except Exception as e:
            self._log_error(f"GitHub commits error: {e}")
            return []
    
    def download_repo_metadata(self, owner: str, repo: str) -> bool:
        """Download repository metadata and save locally"""
        try:
            repo_info = self.get_repo_info(owner, repo)
            if repo_info:
                output_file = os.path.join(self.github_dir, f"{owner}_{repo}_metadata.json")
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(repo_info, f, indent=2, ensure_ascii=False)
                return True
        except Exception as e:
            self._log_error(f"GitHub metadata download error: {e}")
        return False
    
    def sync_github_data(self, source_citadel: str) -> bool:
        """Sync GitHub data from source citadel"""
        try:
            source_github_dir = os.path.join(source_citadel, 'external_sources', 'github')
            if os.path.exists(source_github_dir):
                for file in os.listdir(source_github_dir):
                    if file.endswith('.json'):
                        src_file = os.path.join(source_github_dir, file)
                        dst_file = os.path.join(self.github_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"GitHub sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'github_integration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
