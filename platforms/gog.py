"""
GOG Galaxy platform integration for Jade
"""

import json
import os
import subprocess
from typing import List, Dict, Any

class GOGIntegration:
    """GOG Galaxy platform integration"""
    
    def __init__(self):
        self.gog_path = None
        self.gog_games = []
        
    def find_gog_installation(self) -> str:
        """Find GOG Galaxy installation directory"""
        # Common GOG Galaxy installation paths
        possible_paths = [
            r"C:\Program Files\GOG Galaxy\GalaxyClient.exe",
            r"C:\Program Files (x86)\GOG Galaxy\GalaxyClient.exe"
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return os.path.dirname(path)
        
        return None
    
    def get_installed_games(self) -> List[Dict[str, Any]]:
        """Get list of installed GOG games"""
        # This is a placeholder implementation
        # In a real implementation, this would parse GOG Galaxy data files
        # or use the GOG API
        
        # Sample data for demonstration
        return [
            {
                "id": "gog_11111",
                "title": "Dishonored 2",
                "platform": "gog",
                "executable": "Dishonored2.exe",
                "icon": "dishonored2_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\GOG Galaxy\\Games\\Dishonored 2"
            },
            {
                "id": "gog_22222",
                "title": "Cyberpunk 2077",
                "platform": "gog",
                "executable": "Cyberpunk2077.exe",
                "icon": "cyberpunk2077_icon.png",
                "last_played": "2023-01-01",
                "install_dir": "C:\\Program Files\\GOG Galaxy\\Games\\Cyberpunk 2077"
            }
        ]
    
    def launch_game(self, app_id: str):
        """Launch a GOG game"""
        try:
            # Use GOG Galaxy protocol or executable
            subprocess.run(["goggalaxy://launch/" + app_id], check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def is_gog_running(self) -> bool:
        """Check if GOG Galaxy is running"""
        try:
            import psutil
            for proc in psutil.process_iter(['pid', 'name']):
                if proc.info['name'] == 'GalaxyClient.exe':
                    return True
            return False
        except ImportError:
            # Fallback method if psutil is not available
            return False