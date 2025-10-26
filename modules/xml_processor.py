#!/usr/bin/env python3
"""
XML Processor Module for iAc Citadels
Author: iAc-Lab-Leon
Description: Handle XML parsing, validation, and processing for all Citadels
"""

import xml.etree.ElementTree as ET
import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional

class XMLProcessor:
    """XML processing and validation module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.xml_dir = os.path.join(citadel_path, 'files', 'xml')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.xml_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
    
    def parse_xml(self, xml_file: str) -> Dict[str, Any]:
        """Parse XML file and return structured data"""
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            return self._xml_to_dict(root)
        except ET.ParseError as e:
            self._log_error(f"XML Parse Error: {e}")
            return {}
        except Exception as e:
            self._log_error(f"XML Processing Error: {e}")
            return {}
    
    def _xml_to_dict(self, element: ET.Element) -> Dict[str, Any]:
        """Convert XML element to dictionary"""
        result = {}
        if element.text and element.text.strip():
            result['text'] = element.text.strip()
        
        if element.attrib:
            result['attributes'] = element.attrib
        
        children = {}
        for child in element:
            child_data = self._xml_to_dict(child)
            if child.tag in children:
                if not isinstance(children[child.tag], list):
                    children[child.tag] = [children[child.tag]]
                children[child.tag].append(child_data)
            else:
                children[child.tag] = child_data
        
        if children:
            result.update(children)
        
        return {element.tag: result} if result else {element.tag: element.text}
    
    def validate_xml(self, xml_file: str, schema_file: Optional[str] = None) -> bool:
        """Validate XML file against schema if provided"""
        try:
            tree = ET.parse(xml_file)
            # Basic XML validation
            if schema_file and os.path.exists(schema_file):
                # Add XSD validation here if needed
                pass
            return True
        except ET.ParseError:
            return False
    
    def convert_to_json(self, xml_file: str, output_file: str) -> bool:
        """Convert XML to JSON format"""
        try:
            xml_data = self.parse_xml(xml_file)
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(xml_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            self._log_error(f"XML to JSON conversion error: {e}")
            return False
    
    def process_xml_batch(self, xml_files: List[str]) -> Dict[str, Any]:
        """Process multiple XML files and return combined results"""
        results = {}
        for xml_file in xml_files:
            if os.path.exists(xml_file):
                filename = os.path.basename(xml_file)
                results[filename] = self.parse_xml(xml_file)
        return results
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'xml_processor.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
    
    def sync_xml_data(self, source_citadel: str) -> bool:
        """Sync XML data from source citadel"""
        try:
            source_xml_dir = os.path.join(source_citadel, 'files', 'xml')
            if os.path.exists(source_xml_dir):
                # Copy XML files
                for file in os.listdir(source_xml_dir):
                    if file.endswith('.xml'):
                        src_file = os.path.join(source_xml_dir, file)
                        dst_file = os.path.join(self.xml_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"XML sync error: {e}")
        return False
