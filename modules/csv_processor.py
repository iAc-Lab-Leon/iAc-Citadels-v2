#!/usr/bin/env python3
"""
CSV Processor Module for iAc Citadels
Author: iAc-Lab-Leon
Description: Handle CSV parsing, validation, and processing for all Citadels
"""

import csv
import json
import os
import pandas as pd
from datetime import datetime
from typing import Dict, List, Any, Optional

class CSVProcessor:
    """CSV processing and validation module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.csv_dir = os.path.join(citadel_path, 'files', 'csv')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.csv_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
    
    def parse_csv(self, csv_file: str, delimiter: str = ',') -> List[Dict[str, Any]]:
        """Parse CSV file and return list of dictionaries"""
        try:
            data = []
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f, delimiter=delimiter)
                for row in reader:
                    data.append(dict(row))
            return data
        except Exception as e:
            self._log_error(f"CSV Parse Error: {e}")
            return []
    
    def validate_csv(self, csv_file: str, required_columns: List[str] = None) -> bool:
        """Validate CSV file structure"""
        try:
            with open(csv_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                headers = next(reader)
                
                if required_columns:
                    for col in required_columns:
                        if col not in headers:
                            return False
                return True
        except Exception as e:
            self._log_error(f"CSV Validation Error: {e}")
            return False
    
    def convert_to_json(self, csv_file: str, output_file: str) -> bool:
        """Convert CSV to JSON format"""
        try:
            data = self.parse_csv(csv_file)
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            self._log_error(f"CSV to JSON conversion error: {e}")
            return False
    
    def process_with_pandas(self, csv_file: str) -> Dict[str, Any]:
        """Process CSV using pandas for advanced operations"""
        try:
            df = pd.read_csv(csv_file)
            return {
                'shape': df.shape,
                'columns': df.columns.tolist(),
                'dtypes': df.dtypes.to_dict(),
                'head': df.head().to_dict('records'),
                'describe': df.describe().to_dict()
            }
        except Exception as e:
            self._log_error(f"Pandas processing error: {e}")
            return {}
    
    def merge_csv_files(self, csv_files: List[str], output_file: str) -> bool:
        """Merge multiple CSV files"""
        try:
            all_data = []
            for csv_file in csv_files:
                if os.path.exists(csv_file):
                    data = self.parse_csv(csv_file)
                    all_data.extend(data)
            
            if all_data:
                with open(output_file, 'w', encoding='utf-8', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=all_data[0].keys())
                    writer.writeheader()
                    writer.writerows(all_data)
                return True
        except Exception as e:
            self._log_error(f"CSV merge error: {e}")
        return False
    
    def sync_csv_data(self, source_citadel: str) -> bool:
        """Sync CSV data from source citadel"""
        try:
            source_csv_dir = os.path.join(source_citadel, 'files', 'csv')
            if os.path.exists(source_csv_dir):
                for file in os.listdir(source_csv_dir):
                    if file.endswith('.csv'):
                        src_file = os.path.join(source_csv_dir, file)
                        dst_file = os.path.join(self.csv_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"CSV sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'csv_processor.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
