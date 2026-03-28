"""
Game utility functions for Jade application
"""

import os
import json
from typing import List, Dict, Any
from pathlib import Path

class GameUtils:
    """Utility functions for game management"""
    
    @staticmethod
    def create_game_thumbnail(game_title: str, platform: str, size: tuple = (200, 250)) -> str:
        """Create or retrieve a game thumbnail"""
        # In a real implementation, this would generate or retrieve thumbnails
        # For now, we'll return a placeholder filename
        return f"{platform}_{game_title.replace(' ', '_')}_thumb.png"
    
    @staticmethod
    def sanitize_game_title(title: str) -> str:
        """Sanitize game title for file naming"""
        # Remove invalid characters for filenames
        invalid_chars = '<>:"/\\|?*'
        sanitized = "".join(c for c in title if c not in invalid_chars)
        return sanitized.strip()
    
    @staticmethod
    def get_game_icon_path(game_id: str, platform: str) -> str:
        """Get path to game icon"""
        return f"resources/icons/{platform}_{game_id}.png"
    
    @staticmethod
    def save_game_cache(games: List[Dict[str, Any]], cache_file: str = "cache/games.json"):
        """Save games to cache file"""
        try:
            # Create cache directory if it doesn't exist
            cache_dir = os.path.dirname(cache_file)
            if cache_dir and not os.path.exists(cache_dir):
                os.makedirs(cache_dir)
                
            with open(cache_file, 'w') as f:
                json.dump(games, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving game cache: {e}")
            return False
    
    @staticmethod
    def load_game_cache(cache_file: str = "cache/games.json") -> List[Dict[str, Any]]:
        """Load games from cache file"""
        try:
            if os.path.exists(cache_file):
                with open(cache_file, 'r') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"Error loading game cache: {e}")
            return []
    
    @staticmethod
    def is_valid_executable(executable_path: str) -> bool:
        """Check if an executable path is valid"""
        if not executable_path:
            return False
            
        # Check if file exists and has executable extension
        valid_extensions = ['.exe', '.bat', '.sh', '.app']
        ext = os.path.splitext(executable_path)[1].lower()
        return os.path.isfile(executable_path) and ext in valid_extensions
    
    @staticmethod
    def get_game_metadata(game: Dict[str, Any]) -> Dict[str, Any]:
        """Extract standardized game metadata"""
        return {
            'id': game.get('id', ''),
            'title': game.get('title', 'Unknown Game'),
            'platform': game.get('platform', 'unknown'),
            'executable': game.get('executable', ''),
            'icon': game.get('icon', ''),
            'last_played': game.get('last_played', ''),
            'install_dir': game.get('install_dir', '')
        }