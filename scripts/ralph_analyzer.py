#!/usr/bin/env python3
"""
Ralph Loop - Main Analyzer

Analyzes coding workspace for patterns and generates skills.
"""

import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict
import ast


class RalphAnalyzer:
    """Main analyzer for coding patterns"""
    
    def __init__(self, workspace_path=None):
        self.workspace = workspace_path or os.path.expanduser('~/.openclaw/workspace')
        self.skills_path = os.path.join(self.workspace, 'skills')
        self.patterns = defaultdict(list)
        self.candidates = []
        
    def analyze(self, days_back=30):
        """Run full analysis"""
        print("🔄 Ralph Loop Analysis")
        print("=" * 60)
        
        # Find recent files
        recent_files = self._find_recent_files(days_back)
        print(f"\n📁 Found {len(recent_files)} recent files")
        
        # Analyze patterns
        self._analyze_patterns(recent_files)
        
        # Detect skill candidates
        self._detect_candidates()
        
        # Generate report
        self._generate_report()
        
    def _find_recent_files(self, days_back):
        """Find files modified in last N days"""
        recent = []
        cutoff = datetime.now() - timedelta(days=days_back)
        
        extensions = ['.py', '.ps1', '.sh', '.js', '.ts', '.md']
        
        for root, dirs, files in os.walk(self.workspace):
            # Skip certain directories
            dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', 'node_modules']]
            
            for file in files:
                if any(file.endswith(ext) for ext in extensions):
                    filepath = os.path.join(root, file)
                    try:
                        mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                        if mtime > cutoff:
                            recent.append({
                                'path': filepath,
                                'name': file,
                                'type': self._get_file_type(file),
                                'modified': mtime
                            })
                    except:
                        pass
                        
        return sorted(recent, key=lambda x: x['modified'], reverse=True)
        
    def _get_file_type(self, filename):
        """Determine file type"""
        ext_map = {
            '.py': 'python',
            '.ps1': 'powershell',
            '.sh': 'bash',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.md': 'markdown'
        }
        for ext, ftype in ext_map.items():
            if filename.endswith(ext):
                return ftype
        return 'unknown'
        
    def _analyze_patterns(self, files):
        """Analyze files for patterns"""
        print("\n🔍 Analyzing patterns...")
        
        # Group by type
        by_type = defaultdict(list)
        for f in files:
            by_type[f['type']].append(f)
            
        # Analyze Python files
        if 'python' in by_type:
            self._analyze_python(by_type['python'])
            
        # Analyze PowerShell files
        if 'powershell' in by_type:
            self._analyze_powershell(by_type['powershell'])
            
        # Look for README patterns
        self._analyze_readmes([f for f in files if f['type'] == 'markdown'])
        
    def _analyze_python(self, files):
        """Analyze Python files for patterns"""
        gui_count = 0
        cli_count = 0
        api_count = 0
        
        for f in files:
            try:
                with open(f['path'], 'r') as file:
                    content = file.read()
                    
                # Detect GUI patterns
                if 'tkinter' in content or 'PyQt' in content or 'kivy' in content:
                    gui_count += 1
                    self.patterns['gui'].append(f['path'])
                    
                # Detect CLI patterns
                if 'argparse' in content or 'click' in content or 'typer' in content:
                    cli_count += 1
                    self.patterns['cli'].append(f['path'])
                    
                # Detect API patterns
                if 'requests' in content or 'httpx' in content or 'aiohttp' in content:
                    api_count += 1
                    self.patterns['api'].append(f['path'])
                    
            except:
                pass
                
        print(f"  Python GUI files: {gui_count}")
        print(f"  Python CLI files: {cli_count}")
        print(f"  Python API files: {api_count}")
        
    def _analyze_powershell(self, files):
        """Analyze PowerShell files"""
        count = len(files)
        print(f"  PowerShell files: {count}")
        
        if count > 2:
            self.patterns['powershell'].extend([f['path'] for f in files])
            
    def _analyze_readmes(self, files):
        """Analyze README patterns"""
        count = 0
        for f in files:
            if f['name'].lower() == 'readme.md':
                count += 1
                
        print(f"  README files: {count}")
        
        if count > 3:
            self.patterns['readme_template'] = [f['path'] for f in files if f['name'].lower() == 'readme.md']
            
    def _detect_candidates(self):
        """Detect skill candidates"""
        print("\n🎯 Detecting skill candidates...")
        
        # GUI template skill
        if len(self.patterns['gui']) >= 3:
            self.candidates.append({
                'name': 'gui-template-toolkit',
                'description': 'Reusable tkinter GUI patterns and templates',
                'source_files': self.patterns['gui'][:5],
                'reason': f"Found {len(self.patterns['gui'])} GUI files"
            })
            
        # CLI template skill
        if len(self.patterns['cli']) >= 2:
            self.candidates.append({
                'name': 'cli-template-toolkit',
                'description': 'CLI application templates with argparse',
                'source_files': self.patterns['cli'][:5],
                'reason': f"Found {len(self.patterns['cli'])} CLI files"
            })
            
        # API client skill
        if len(self.patterns['api']) >= 2:
            self.candidates.append({
                'name': 'api-client-toolkit',
                'description': 'API client patterns and utilities',
                'source_files': self.patterns['api'][:5],
                'reason': f"Found {len(self.patterns['api'])} API files"
            })
            
        # PowerShell converter skill
        if len(self.patterns['powershell']) >= 2:
            self.candidates.append({
                'name': 'powershell-converter',
                'description': 'Convert PowerShell scripts to Python',
                'source_files': self.patterns['powershell'][:5],
                'reason': f"Found {len(self.patterns['powershell'])} PowerShell files"
            })
            
        print(f"  Found {len(self.candidates)} skill candidates")
        
    def _generate_report(self):
        """Generate analysis report"""
        print("\n📊 Ralph Loop Report")
        print("=" * 60)
        
        if not self.candidates:
            print("\n✅ No new skill candidates detected")
            print("   Keep coding! Patterns will emerge.")
            return
            
        print("\n🎓 Recommended Skills to Create:")
        print("-" * 60)
        
        for i, candidate in enumerate(self.candidates, 1):
            print(f"\n{i}. {candidate['name']}")
            print(f"   Description: {candidate['description']}")
            print(f"   Reason: {candidate['reason']}")
            print(f"   Source files: {len(candidate['source_files'])}")
            print("   To create: skill-factory create " + candidate['name'])
            
        print("\n" + "=" * 60)
        print("\nNext steps:")
        print("  1. Review the suggested skills above")
        print("  2. Create skills using: skill-factory create <name>")
        print("  3. Publish to GitHub: github-skill-publisher")
        print("\nRun this analysis regularly to keep your skill library growing!")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Ralph Loop - Coding pattern analyzer')
    parser.add_argument('--workspace', help='Path to workspace')
    parser.add_argument('--days', type=int, default=30, help='Days back to analyze')
    
    args = parser.parse_args()
    
    analyzer = RalphAnalyzer(workspace_path=args.workspace)
    analyzer.analyze(days_back=args.days)


if __name__ == '__main__':
    main()
