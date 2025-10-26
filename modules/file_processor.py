#!/usr/bin/env python3
"""
Multi-Format File Processor for iAc Citadels
Author: iAc-Lab-Leon
Description: Handle PDF, TXT, YAML, DOCX and other file formats for all Citadels
"""

import os
import json
import yaml
from datetime import datetime
from typing import Dict, List, Any, Optional
import mimetypes

# Optional imports for advanced file processing
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

class FileProcessor:
    """Multi-format file processing module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.files_dir = os.path.join(citadel_path, 'files')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.files_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Create subdirectories for different file types
        self.subdirs = ['pdf', 'txt', 'yaml', 'docx', 'images', 'archives']
        for subdir in self.subdirs:
            os.makedirs(os.path.join(self.files_dir, subdir), exist_ok=True)
    
    def process_file(self, file_path: str) -> Dict[str, Any]:
        """Process file based on its type and return metadata"""
        try:
            if not os.path.exists(file_path):
                return {'error': 'File not found'}
            
            file_info = {
                'filename': os.path.basename(file_path),
                'path': file_path,
                'size': os.path.getsize(file_path),
                'modified': datetime.fromtimestamp(os.path.getmtime(file_path)).isoformat(),
                'mime_type': mimetypes.guess_type(file_path)[0],
                'extension': os.path.splitext(file_path)[1].lower()
            }
            
            # Process based on file type
            if file_info['extension'] == '.pdf':
                file_info.update(self._process_pdf(file_path))
            elif file_info['extension'] == '.txt':
                file_info.update(self._process_txt(file_path))
            elif file_info['extension'] in ['.yml', '.yaml']:
                file_info.update(self._process_yaml(file_path))
            elif file_info['extension'] == '.docx':
                file_info.update(self._process_docx(file_path))
            else:
                file_info['content_preview'] = self._get_file_preview(file_path)
            
            return file_info
        except Exception as e:
            self._log_error(f"File processing error: {e}")
            return {'error': str(e)}
    
    def _process_pdf(self, file_path: str) -> Dict[str, Any]:
        """Process PDF file"""
        if not PDF_AVAILABLE:
            return {'error': 'PDF processing not available - install PyPDF2'}
        
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                return {
                    'page_count': len(pdf_reader.pages),
                    'content_preview': pdf_reader.pages[0].extract_text()[:500] if pdf_reader.pages else '',
                    'metadata': pdf_reader.metadata
                }
        except Exception as e:
            return {'error': f'PDF processing failed: {e}'}
    
    def _process_txt(self, file_path: str) -> Dict[str, Any]:
        """Process text file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                return {
                    'line_count': len(content.splitlines()),
                    'word_count': len(content.split()),
                    'content_preview': content[:500],
                    'full_content': content
                }
        except Exception as e:
            return {'error': f'Text processing failed: {e}'}
    
    def _process_yaml(self, file_path: str) -> Dict[str, Any]:
        """Process YAML file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                yaml_data = yaml.safe_load(file)
                return {
                    'yaml_data': yaml_data,
                    'is_valid_yaml': True,
                    'content_preview': str(yaml_data)[:500]
                }
        except yaml.YAMLError as e:
            return {'error': f'YAML parsing failed: {e}', 'is_valid_yaml': False}
        except Exception as e:
            return {'error': f'YAML processing failed: {e}'}
    
    def _process_docx(self, file_path: str) -> Dict[str, Any]:
        """Process DOCX file"""
        if not DOCX_AVAILABLE:
            return {'error': 'DOCX processing not available - install python-docx'}
        
        try:
            doc = Document(file_path)
            paragraphs = [p.text for p in doc.paragraphs]
            return {
                'paragraph_count': len(paragraphs),
                'content_preview': ' '.join(paragraphs)[:500],
                'full_content': ' '.join(paragraphs)
            }
        except Exception as e:
            return {'error': f'DOCX processing failed: {e}'}
    
    def _get_file_preview(self, file_path: str, max_size: int = 500) -> str:
        """Get preview of file content"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                return file.read(max_size)
        except:
            return '[Binary file - preview not available]'
    
    def convert_to_json(self, file_path: str, output_path: str) -> bool:
        """Convert file content to JSON format"""
        try:
            file_info = self.process_file(file_path)
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(file_info, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            self._log_error(f"File to JSON conversion error: {e}")
            return False
    
    def batch_process_files(self, file_paths: List[str]) -> Dict[str, Any]:
        """Process multiple files and return combined results"""
        results = {}
        for file_path in file_paths:
            if os.path.exists(file_path):
                filename = os.path.basename(file_path)
                results[filename] = self.process_file(file_path)
        return results
    
    def sync_files(self, source_citadel: str) -> bool:
        """Sync files from source citadel"""
        try:
            source_files_dir = os.path.join(source_citadel, 'files')
            if os.path.exists(source_files_dir):
                for root, dirs, files in os.walk(source_files_dir):
                    for file in files:
                        src_file = os.path.join(root, file)
                        rel_path = os.path.relpath(src_file, source_files_dir)
                        dst_file = os.path.join(self.files_dir, rel_path)
                        os.makedirs(os.path.dirname(dst_file), exist_ok=True)
                        
                        with open(src_file, 'rb') as f:
                            content = f.read()
                        with open(dst_file, 'wb') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"File sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'file_processor.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
