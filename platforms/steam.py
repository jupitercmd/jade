"""
Steam platform integration for Jade
"""

import json
import os
import subprocess
from typing import List, Dict, Any

class SteamIntegration:
    """Steam platform integration"""
    
    def __init__(self, steam_path: str = None):
        self.steam_path = steam_path
        self.steam_apps = []
        
    def find_steam_installation(self) -> str:
        """Find Steam installation directory"""
        # Common Steam installation paths
        possible_paths = [
            r"C:\Program Files (x86)\Steam\steam.exe",
            r"C:\Program Files\Steam\steam.exe",
            os.path.expandvars(r"%USERPROFILE%\Steam\steam.exe")
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return os.path.dirname(path)
        
        return None
    
    def get_installed_games(self) -> List[Dict[str, Any]]:
        """Get list of installed Steam games"""
        # This is a placeholder implementation
        # In a real implementation, this would parse Steam library files
        # or use the Steamworks API
        
        # Sample data for demonstration
        return [
            {
                "id": "steam_730",
                "title": "Counter-Strike 2",
                "platform": "steam",
                "executable": "csgo.exe",
                "icon": "csgo_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\Steam\\steamapps\\common\\Counter-Strike Global Offensive"
            },
            {
                "id": "steam_440",
                "title": "Team Fortress 2",
                "platform": "steam",
                "executable": "hl2.exe",
                "icon": "tf2_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\Steam\\steamapps\\common\\Team Fortress 2"
            }
        ]
    
    def launch_game(self, app_id: str):
        """Launch a Steam game"""
        try:
            # Use Steam's protocol handler
            subprocess.run(["steam://run/" + app_id], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def is_steam_running(self) -> bool:
        """Check if Steam client is running"""
        try:
            import psutil
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'] == 'steam.exe':
                    return True
            return False
        except ImportError:
            # Fallback method if psutil is not available
            return False

    def get_steam_big_picture_mode(self) -> bool:
        """Check if Steam Big Picture mode is available"""
        # This would check if Steam is installed and accessible
        return self.find_steam_installation() is not None