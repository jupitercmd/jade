"""
Epic Games platform integration for Jade
"""

import json
import os
import subprocess
from typing import List, Dict, Any

class EpicGamesIntegration:
    """Epic Games platform integration"""
    
    def __init__(self):
        self.epic_path = None
        self.epic_games = []
        
    def find_epic_installation(self) -> str:
        """Find Epic Games installation directory"""
        # Common Epic Games installation paths
        possible_paths = [
            r"C:\Program Files\Epic Games\Launcher\Engine\Binaries\Win64\EpicGamesLauncher.exe",
            r"C:\Program Files (x86)\Epic Games\Launcher\Engine\Binaries\Win64\EpicGamesLauncher.exe"
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return os.path.dirname(path)
        
        return None
    
    def get_installed_games(self) -> List[Dict[str, Any]]:
        """Get list of installed Epic Games"""
        # This is a placeholder implementation
        # In a real implementation, this would parse Epic Games data files
        # or use the Epic Games API
        
        # Sample data for demonstration
        return [
            {
                "id": "epic_12345",
                "title": "Fortnite",
                "platform": "epic",
                "executable": "FortniteClient-Win64-Shipping.exe",
                "icon": "fortnite_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\Epic Games\\Fortnite"
            },
            {
                "id": "epic_67890",
                "title": "Rocket League",
                "platform": "epic",
                "executable": "RocketLeague.exe",
                "icon": "rocket_league_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\Epic Games\\RocketLeague"
            }
        ]
    
    def launch_game(self, app_id: str):
        """Launch an Epic Games game"""
        try:
            # Use Epic Games Launcher protocol
            subprocess.run(["com.epicgames.launcher://apps/" + app_id + "?action=launch"], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def is_epic_running(self) -> bool:
        """Check if Epic Games Launcher is running"""
        try:
            import psutil
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'] == 'EpicGamesLauncher.exe':
                    return True
            return False
        except ImportError:
            # Fallback method if psutil is not available
            return False