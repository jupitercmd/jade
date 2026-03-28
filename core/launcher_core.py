import json
import os
from typing import List, Dict, Any
from pathlib import Path

class LauncherCore:
    """Core launcher functionality"""
    
    def __init__(self, config_path: str = "config/config.json"):
        self.config_path = config_path
        self.config = self._load_config()
        self.games = []
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Return default configuration
            return {
                "version": "1.0.0",
                "controller": {
                    "deadzone": 0.2,
                    "sensitivity": 1.0,
                    "auto_detect": True
                },
                "launcher": {
                    "show_hidden_games": False,
                    "auto_update": True,
                    "cache_duration_minutes": 60
                },
                "platforms": {
                    "steam": {"enabled": True},
                    "epic": {"enabled": True},
                    "gog": {"enabled": True},
                    "local": {"enabled": True}
                }
            }
    
    def scan_games(self) -> List[Dict[str, Any]]:
        """Scan for games across all enabled platforms"""
        self.games = []
        
        # Scan Steam games
        if self.config["platforms"]["steam"]["enabled"]:
            steam_games = self._scan_steam_games()
            self.games.extend(steam_games)
            
        # Scan Epic Games
        if self.config["platforms"]["epic"]["enabled"]:
            epic_games = self._scan_epic_games()
            self.games.extend(epic_games)
            
        # Scan GOG games
        if self.config["platforms"]["gog"]["enabled"]:
            gog_games = self._scan_gog_games()
            self.games.extend(gog_games)
            
        # Scan local games
        if self.config["platforms"]["local"]["enabled"]:
            local_games = self._scan_local_games()
            self.games.extend(local_games)
            
        return self.games
    
    def _scan_steam_games(self) -> List[Dict[str, Any]]:
        """Scan for Steam games"""
        # This would use Steamworks API or parse Steam library files
        # Placeholder implementation
        return [
            {
                "id": "steam_12345",
                "title": "Sample Steam Game",
                "platform": "steam",
                "executable": "game.exe",
                "icon": "steam_icon.png",
                "last_played": "2023-01-01"
            }
        ]
    
    def _scan_epic_games(self) -> List[Dict[str, Any]]:
        """Scan for Epic Games"""
        # This would use Epic Games API or parse installation files
        # Placeholder implementation
        return [
            {
                "id": "epic_67890",
                "title": "Sample Epic Game",
                "platform": "epic",
                "executable": "Game.exe",
                "icon": "epic_icon.png",
                "last_played": "2023-01-01"
            }
        ]
    
    def _scan_gog_games(self) -> List[Dict[str, Any]]:
        """Scan for GOG games"""
        # This would use GOG Galaxy API or parse installation files
        # Placeholder implementation
        return [
            {
                "id": "gog_11111",
                "title": "Sample GOG Game",
                "platform": "gog",
                "executable": "game.exe",
                "icon": "gog_icon.png",
                "last_played": "2023-01-01"
            }
        ]
    
    def _scan_local_games(self) -> List[Dict[str, Any]]:
        """Scan for local games"""
        # This would scan predefined directories for executables
        # Placeholder implementation
        return [
            {
                "id": "local_22222",
                "title": "Sample Local Game",
                "platform": "local",
                "executable": "game.exe",
                "icon": "local_icon.png",
                "last_played": "2023-01-01"
            }
        ]
    
    def launch_game(self, game_id: str):
        """Launch a game by ID"""
        # Find the game and launch it
        for game in self.games:
            if game["id"] == game_id:
                # Launch the game based on platform
                if game["platform"] == "steam":
                    self._launch_steam_game(game)
                elif game["platform"] == "epic":
                    self._launch_epic_game(game)
                elif game["platform"] == "gog":
                    self._launch_gog_game(game)
                else:
                    self._launch_local_game(game)
                return True
        return False
    
    def _launch_steam_game(self, game: Dict[str, Any]):
        """Launch a Steam game"""
        import subprocess
        try:
            # This would typically use Steam's protocol handler
            subprocess.run(["steam://run/" + game["id"].split("_")[1]], check=True)
        except subprocess.CalledProcessError:
            pass
    
    def _launch_epic_game(self, game: Dict[str, Any]):
        """Launch an Epic Game"""
        # Implementation would depend on Epic Games launcher
        pass
    
    def _launch_gog_game(self, game: Dict[str, Any]):
        """Launch a GOG game"""
        # Implementation would depend on GOG Galaxy launcher
        pass
    
    def _launch_local_game(self, game: Dict[str, Any]):
        """Launch a local game"""
        import subprocess
        try:
            subprocess.run([game["executable"]], check=True)
        except subprocess.CalledProcessError:
            pass
    
    def get_games(self) -> List[Dict[str, Any]]:
        """Get the list of games"""
        return self.games