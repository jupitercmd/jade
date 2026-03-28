"""
Local games integration for Jade
"""

import os
import glob
from typing import List, Dict, Any
from pathlib import Path

class LocalGamesIntegration:
    """Local games integration"""
    
    def __init__(self, scan_paths: List[str] = None):
        self.scan_paths = scan_paths or [
            r"C:\Program Files\Steam\steamapps\common",
            r"C:\Program Files\Epic Games",
            r"C:\Program Files\GOG Galaxy\Games",
            r"C:\Games",
            str(Path.home() / "Games")
        ]
        self.local_games = []
        
    def get_installed_games(self) -> List[Dict[str, Any]]:
        """Get list of installed local games"""
        games = []
        
        # Scan each path for executable files
        for path in self.scan_paths:
            if os.path.exists(path):
                games.extend(self._scan_directory(path))
                
        return games
    
    def _scan_directory(self, directory: str) -> List[Dict[str, Any]]:
        """Scan a directory for games"""
        games = []
        
        # Look for common executable files
        executable_extensions = ['.exe', '.bat', '.sh']
        
        # Find all directories that might contain games
        for root, dirs, files in os.walk(directory):
            # Look for executables in the directory
            executables = [f for f in files if any(f.lower().endswith(ext) for ext in executable_extensions)]
            
            if executables:
                # Get directory name as game name
                game_name = os.path.basename(root)
                
                # Use the first executable found as the main executable
                main_executable = executables[0]
                
                games.append({
                    "id": f"local_{hash(root) % 1000000}",
                    "title": game_name,
                    "platform": "local",
                    "executable": main_executable,
                    "icon": "local_icon.png",
                    "last_played": "2023-01-01",
                    "install_dir": root
                })
                
        return games
    
    def add_scan_path(self, path: str):
        """Add a new path to scan for games"""
        if path not in self.scan_paths:
            self.scan_paths.append(path)
    
    def remove_scan_path(self, path: str):
        """Remove a path from scanning"""
        if path in self.scan_paths:
            self.scan_paths.remove(path)