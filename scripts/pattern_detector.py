#!/usr/bin/env python3
"""
Pattern Detector - Extract reusable patterns from code
"""

import os
import re
from pathlib import Path


class PatternDetector:
    """Detect patterns in code files"""
    
    # Known patterns to look for
    PATTERNS = {
        'python': {
            'tkinter_boilerplate': {
                'name': 'tkinter_boilerplate',
                'description': 'Standard tkinter GUI boilerplate',
                'indicators': ['import tkinter', 'class.*App', 'def __init__.*root'],
                'category': 'gui'
            },
            'argparse_cli': {
                'name': 'argparse_cli',
                'description': 'CLI with argparse',
                'indicators': ['import argparse', 'ArgumentParser', 'parse_args'],
                'category': 'cli'
            },
            'requests_api': {
                'name': 'requests_api',
                'description': 'API client with requests',
                'indicators': ['import requests', 'requests.get', 'requests.post'],
                'category': 'api'
            },
            'logging_setup': {
                'name': 'logging_setup',
                'description': 'Standard logging configuration',
                'indicators': ['import logging', 'logging.basicConfig', 'getLogger'],
                'category': 'utility'
            },
            'threading_pattern': {
                'name': 'threading_pattern',
                'description': 'Background thread for UI',
                'indicators': ['import threading', 'Thread(target', 'start()'],
                'category': 'concurrency'
            }
        },
        'powershell': {
            'admin_check': {
                'name': 'admin_check',
                'description': 'Administrator privilege check',
                'indicators': ['#Requires -RunAsAdministrator', 'IsInRole'],
                'category': 'security'
            },
            'color_output': {
                'name': 'color_output',
                'description': 'Colored console output',
                'indicators': ['ForegroundColor', 'Write-Host', 'Green'],
                'category': 'ui'
            }
        }
    }
    
    def __init__(self):
        self.detected = {}
        
    def detect_in_file(self, filepath):
        """Detect patterns in a single file"""
        ext = Path(filepath).suffix.lower()
        
        type_map = {'.py': 'python', '.ps1': 'powershell'}
        file_type = type_map.get(ext)
        
        if not file_type or file_type not in self.PATTERNS:
            return []
            
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except:
            return []
            
        found = []
        for pattern_name, pattern_info in self.PATTERNS[file_type].items():
            matches = 0
            for indicator in pattern_info['indicators']:
                if re.search(indicator, content, re.IGNORECASE):
                    matches += 1
                    
            if matches >= len(pattern_info['indicators']) / 2:
                found.append({
                    'name': pattern_name,
                    'info': pattern_info,
                    'confidence': matches / len(pattern_info['indicators'])
                })
                
        return found
        
    def scan_directory(self, directory):
        """Scan directory for patterns"""
        print(f"Scanning {directory} for patterns...")
        
        results = {}
        
        for root, dirs, files in os.walk(directory):
            dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__']]
            
            for file in files:
                filepath = os.path.join(root, file)
                patterns = self.detect_in_file(filepath)
                
                if patterns:
                    results[filepath] = patterns
                    
        return results


if __name__ == '__main__':
    import sys
    
    detector = PatternDetector()
    
    if len(sys.argv) > 1:
        directory = sys.argv[1]
    else:
        directory = os.path.expanduser('~/.openclaw/workspace')
        
    results = detector.scan_directory(directory)
    
    print(f"\nFound patterns in {len(results)} files:")
    for filepath, patterns in results.items():
        print(f"\n{filepath}:")
        for p in patterns:
            print(f"  - {p['name']} ({p['info']['category']}) - {p['confidence']:.0%} confidence")
