#!/usr/bin/env python3
"""
RSS Feed Processor Module for iAc Citadels
Author: iAc-Lab-Leon
Description: Handle RSS feed parsing, validation, and processing for all Citadels
"""

import feedparser
import json
import os
import requests
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import xml.etree.ElementTree as ET

class RSSProcessor:
    """RSS feed processing and validation module"""
    
    def __init__(self, citadel_path: str):
        self.citadel_path = citadel_path
        self.rss_dir = os.path.join(citadel_path, 'files', 'rss')
        self.log_dir = os.path.join(citadel_path, 'logs')
        os.makedirs(self.rss_dir, exist_ok=True)
        os.makedirs(self.log_dir, exist_ok=True)
        self.feeds_config = os.path.join(citadel_path, 'external_sources', 'rss_feeds.json')
    
    def parse_rss_feed(self, feed_url: str) -> Dict[str, Any]:
        """Parse RSS feed and return structured data"""
        try:
            feed = feedparser.parse(feed_url)
            if feed.bozo:
                self._log_error(f"RSS feed parsing warning: {feed.bozo_exception}")
            
            return {
                'title': feed.feed.get('title', ''),
                'description': feed.feed.get('description', ''),
                'link': feed.feed.get('link', ''),
                'language': feed.feed.get('language', ''),
                'updated': feed.feed.get('updated', ''),
                'entries': [
                    {
                        'title': entry.get('title', ''),
                        'link': entry.get('link', ''),
                        'description': entry.get('description', ''),
                        'published': entry.get('published', ''),
                        'author': entry.get('author', ''),
                        'tags': [tag.term for tag in entry.get('tags', [])]
                    }
                    for entry in feed.entries
                ]
            }
        except Exception as e:
            self._log_error(f"RSS Parse Error: {e}")
            return {}
    
    def validate_rss_feed(self, feed_url: str) -> bool:
        """Validate RSS feed URL and structure"""
        try:
            response = requests.get(feed_url, timeout=10)
            if response.status_code == 200:
                feed = feedparser.parse(response.content)
                return len(feed.entries) > 0
            return False
        except Exception as e:
            self._log_error(f"RSS Validation Error: {e}")
            return False
    
    def save_feed_data(self, feed_data: Dict[str, Any], filename: str) -> bool:
        """Save RSS feed data to JSON file"""
        try:
            output_file = os.path.join(self.rss_dir, f"{filename}.json")
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(feed_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            self._log_error(f"RSS save error: {e}")
            return False
    
    def process_multiple_feeds(self, feed_urls: List[str]) -> Dict[str, Any]:
        """Process multiple RSS feeds and return combined results"""
        results = {}
        for feed_url in feed_urls:
            try:
                feed_data = self.parse_rss_feed(feed_url)
                if feed_data:
                    feed_title = feed_data.get('title', 'unknown')
                    results[feed_title] = feed_data
            except Exception as e:
                self._log_error(f"Error processing feed {feed_url}: {e}")
        return results
    
    def filter_recent_entries(self, feed_data: Dict[str, Any], days: int = 7) -> Dict[str, Any]:
        """Filter RSS entries from the last N days"""
        try:
            cutoff_date = datetime.now() - timedelta(days=days)
            filtered_entries = []
            
            for entry in feed_data.get('entries', []):
                try:
                    if entry.get('published'):
                        pub_date = datetime.strptime(entry['published'], '%a, %d %b %Y %H:%M:%S %Z')
                        if pub_date >= cutoff_date:
                            filtered_entries.append(entry)
                except ValueError:
                    # If date parsing fails, include the entry
                    filtered_entries.append(entry)
            
            feed_data['entries'] = filtered_entries
            return feed_data
        except Exception as e:
            self._log_error(f"RSS filtering error: {e}")
            return feed_data
    
    def sync_rss_feeds(self, source_citadel: str) -> bool:
        """Sync RSS feed data from source citadel"""
        try:
            source_rss_dir = os.path.join(source_citadel, 'files', 'rss')
            if os.path.exists(source_rss_dir):
                for file in os.listdir(source_rss_dir):
                    if file.endswith('.json'):
                        src_file = os.path.join(source_rss_dir, file)
                        dst_file = os.path.join(self.rss_dir, file)
                        with open(src_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                        with open(dst_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                return True
        except Exception as e:
            self._log_error(f"RSS sync error: {e}")
        return False
    
    def _log_error(self, message: str):
        """Log error message"""
        timestamp = datetime.utcnow().isoformat()
        log_file = os.path.join(self.log_dir, 'rss_processor.log')
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] ERROR: {message}\n")
