#!/usr/bin/env python3
"""
Jade - PC Gaming Console Application
"""

import sys
import os
import pygame
import json
from pathlib import Path

# Add the project root to the path
sys.path.insert(0, str(Path(__file__).parent))

from core.controller_manager import ControllerManager
from core.desktop_integration import DesktopIntegration
from core.launcher_core import LauncherCore

class JadeApp:
    """Main Jade application class"""
    
    def __init__(self):
        self.controller_manager = ControllerManager()
        self.desktop_integration = DesktopIntegration()
        self.launcher_core = LauncherCore()
        
        # Initialize pygame for controller support
        self.controller_manager.initialize_pygame()
        
        # Load configuration
        self.config = self._load_config()
        
        # Game data
        self.games = []
        
    def _load_config(self) -> dict:
        """Load application configuration"""
        try:
            with open("config/config.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def initialize(self):
        """Initialize the application"""
        print("Initializing Jade...")
        
        # Detect controllers
        controllers = self.controller_manager.enumerate_controllers()
        print(f"Detected {len(controllers)} controllers")
        
        if controllers:
            active_controller = self.controller_manager.detect_active_controller()
            print(f"Active controller: {active_controller}")
        
        # Scan for games
        print("Scanning for games...")
        self.games = self.launcher_core.scan_games()
        print(f"Found {len(self.games)} games")
        
        # Display games
        for game in self.games[:5]:  # Show first 5 games
            print(f"- {game['title']} ({game['platform']})")
        
        return True
    
    def run(self):
        """Main application loop"""
        running = True
        
        # Initialize the application
        if not self.initialize():
            print("Failed to initialize Jade")
            return
        
        print("Jade is running. Press ESC to exit.")
        
        # Main loop
        clock = pygame.time.Clock()
        while running:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                else:
                    # Handle controller input
                    controller_action = self.controller_manager.handle_input(event)
                    if controller_action:
                        self.handle_controller_action(controller_action)
            
            # Update game loop
            clock.tick(60)
        
        print("Shutting down Jade...")
    
    def handle_controller_action(self, action: dict):
        """Handle controller actions"""
        # This would be implemented based on the actual controller mapping
        pass

def main():
    """Entry point for the application"""
    app = JadeApp()
    app.run()

if __name__ == "__main__":
    main()