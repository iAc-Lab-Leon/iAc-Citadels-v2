#!/usr/bin/env python3
"""
OpenRouter Integration for iAc Citadels
Author: iAc-Lab-Leon
Description: Integrate OpenRouter API for AI model access across all Citadels
"""

import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional

class OpenRouterIntegration:
    """OpenRouter API integration module"""
    
    def __init__(self, citadel_path: str, api_key: Optional[str] = None):
        self.citadel_path = citadel_path
        self.openrouter_dir = os.path.join(citadel_path, 'external_sources', 'openrouter')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.openrouter_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        self.api_base = "https://openrouter.ai/api/v1"
        self.api_key = api_key
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}' if api_key else None
        }
    
    def get_available_models(self) -> List[Dict[str, Any]]:
        """Get list of available models from OpenRouter"""
        try:
            url = f"{self.api_base}/models"
            response = requests.get(url, headers=self.headers, timeout=30)
            if response.status_code == 200:
                return response.json().get('data', [])
            return []
        except Exception as e:
            self._log_error(f"OpenRouter models error: {e}")
            return []
    
    def chat_completion(self, model: str, messages: List[Dict[str, str]], **kwargs) -> Dict[str, Any]:
        """Send chat completion request to OpenRouter"""
        try:
            url = f"{self.api_base}/chat/completions"
            payload = {
                'model': model,
                'messages': messages,
                **kwargs
            }
            response = requests.post(url, headers=self.headers, json=payload, timeout=60)
            if response.status_code == 200:
                return response.json()
            else:
                self._log_error(f"OpenRouter API error: {response.status_code} - {response.text}")
                return {}
        except Exception as e:
            self._log_error(f"OpenRouter chat error: {e}")
            return {}
    
    def save_conversation(self, conversation_data: Dict[str, Any], filename: str) -> bool:
        """Save conversation data to file"""
        try:
            output_file = os.path.join(self.openrouter_dir, f"{filename}.json")
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(conversation_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            self._log_error(f"OpenRouter save error: {e}")
            return False
    
    def process_with_ai(self, text: str, model: str = "openai/gpt-3.5-turbo") -> str:
        """Process text with AI model"""
        try:
            messages = [
                {"role": "user", "content": text}
            ]
            response = self.chat_completion(model, messages)
            if response and 'choices' in response:
                return response['choices'][0]['message']['content']
            return ""
        except Exception as e:
            self._log_error(f"AI processing error: {e}")
            return ""
    
    def sync_openrouter_data(self, source_citadel: str) -> bool:
        """Sync OpenRouter data from source citadel"""
        try:
            source_openrouter_dir = os.path.join(source_citadel, 'external_sources', 'openrouter')
            if os.path.exists(source_openrouter_dir):
                for file in os.listdir(source_openrouter_dir):
                    if file.endswith('.json'):
                        src_file = os.path.join(source_openrouter_dir, file)
                        dst_file = os.path.join(self.openrouter_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"OpenRouter sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'openrouter_integration.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
