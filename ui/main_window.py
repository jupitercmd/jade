"""
Main window UI for Jade application
"""

import sys
import pygame
from typing import List, Dict, Any

class MainWindow:
    """Main application window"""
    
    def __init__(self, width: int = 1280, height: int = 720):
        self.width = width
        self.height = height
        self.screen = None
        self.clock = None
        self.running = False
        
        # Initialize pygame
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Jade - PC Gaming Console")
        self.clock = pygame.time.Clock()
        
        # Colors
        self.colors = {
            'background': (30, 30, 40),
            'primary': (70, 130, 180),
            'secondary': (100, 180, 255),
            'accent': (255, 105, 180),
            'text': (240, 240, 240),
            'text_secondary': (180, 180, 180),
            'border': (60, 60, 70)
        }
        
        # Fonts
        self.fonts = {
            'title': pygame.font.SysFont(None, 48),
            'heading': pygame.font.SysFont(None, 36),
            'body': pygame.font.SysFont(None, 24)
        }
        
        # Game data
        self.games = []
        self.selected_game_index = 0
        self.game_grid_offset_x = 100
        self.game_grid_offset_y = 150
        self.game_grid_columns = 4
        self.game_size = (200, 250)
        self.game_spacing = 20
        
    def set_games(self, games: List[Dict[str, Any]]):
        """Set the list of games to display"""
        self.games = games
        self.selected_game_index = 0
        
    def draw(self):
        """Draw the main window"""
        # Fill background
        self.screen.fill(self.colors['background'])
        
        # Draw title
        title_text = self.fonts['title'].render("Jade - Gaming Console", True, self.colors['text'])
        title_rect = title_text.get_rect(center=(self.width//2, 50))
        self.screen.blit(title_text, title_rect)
        
        # Draw subtitle
        subtitle_text = self.fonts['heading'].render("Select a game to launch", True, self.colors['text_secondary'])
        subtitle_rect = subtitle_text.get_rect(center=(self.width//2, 100))
        self.screen.blit(subtitle_text, subtitle_rect)
        
        # Draw game grid
        self._draw_game_grid()
        
        # Draw controller instructions
        self._draw_controller_instructions()
        
        # Update display
        pygame.display.flip()
        
    def _draw_game_grid(self):
        """Draw the grid of games"""
        if not self.games:
            return
            
        # Calculate grid dimensions
        rows = (len(self.games) + self.game_grid_columns - 1) // self.game_grid_columns
        
        # Draw each game
        for i, game in enumerate(self.games):
            col = i % self.game_grid_columns
            row = i // self.game_grid_columns
            
            # Calculate position
            x = self.game_grid_offset_x + col * (self.game_size[0] + self.game_spacing)
            y = self.game_grid_offset_y + row * (self.game_size[1] + self.game_spacing)
            
            # Highlight selected game
            if i == self.selected_game_index:
                pygame.draw.rect(self.screen, self.colors['accent'], 
                               (x-5, y-5, self.game_size[0]+10, self.game_size[1]+10), 3)
            
            # Draw game rectangle
            pygame.draw.rect(self.screen, self.colors['primary'], 
                           (x, y, self.game_size[0], self.game_size[1]), 0, 10)
            
            # Draw game title
            title_text = self.fonts['body'].render(game['title'], True, self.colors['text'])
            title_rect = title_text.get_rect(center=(x + self.game_size[0]//2, y + self.game_size[1] - 30))
            self.screen.blit(title_text, title_rect)
            
            # Draw platform indicator
            platform_text = self.fonts['body'].render(game['platform'].upper(), True, self.colors['secondary'])
            platform_rect = platform_text.get_rect(center=(x + self.game_size[0]//2, y + self.game_size[1] - 10))
            self.screen.blit(platform_text, platform_rect)
            
    def _draw_controller_instructions(self):
        """Draw controller usage instructions"""
        instructions = [
            "CONTROLLER CONTROLS:",
            "DPAD/STICK: Navigate games",
            "A/ENTER: Launch game",
            "B/ESC: Back/Exit",
            "X: Open keyboard",
            "START: System menu"
        ]
        
        y_offset = self.height - 150
        for i, instruction in enumerate(instructions):
            text = self.fonts['body'].render(instruction, True, self.colors['text_secondary'])
            self.screen.blit(text, (50, y_offset + i * 25))
            
    def handle_input(self, event) -> str:
        """Handle input events and return action"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_game_index = max(0, self.selected_game_index - self.game_grid_columns)
                return "navigate"
            elif event.key == pygame.K_DOWN:
                self.selected_game_index = min(len(self.games) - 1, self.selected_game_index + self.game_grid_columns)
                return "navigate"
            elif event.key == pygame.K_LEFT:
                self.selected_game_index = max(0, self.selected_game_index - 1)
                return "navigate"
            elif event.key == pygame.K_RIGHT:
                self.selected_game_index = min(len(self.games) - 1, self.selected_game_index + 1)
                return "navigate"
            elif event.key == pygame.K_RETURN or event.key == pygame.K_a:
                return "launch"
            elif event.key == pygame.K_ESCAPE or event.key == pygame.K_b:
                return "exit"
            elif event.key == pygame.K_x:
                return "keyboard"
                
        elif event.type == pygame.JOYBUTTONDOWN:
            if event.button == 0:  # A button
                return "launch"
            elif event.button == 1:  # B button
                return "exit"
            elif event.button == 2:  # X button
                return "keyboard"
            elif event.button == 7:  # Start button
                return "menu"
                
        elif event.type == pygame.JOYAXISMOTION:
            # Handle analog stick movements for navigation
            if abs(event.value) > 0.5:
                if event.axis == 0:  # Left stick X-axis
                    if event.value < -0.5:
                        self.selected_game_index = max(0, self.selected_game_index - 1)
                        return "navigate"
                    elif event.value > 0.5:
                        self.selected_game_index = min(len(self.games) - 1, self.selected_game_index + 1)
                        return "navigate"
                elif event.axis == 1:  # Left stick Y-axis
                    if event.value < -0.5:
                        self.selected_game_index = max(0, self.selected_game_index - self.game_grid_columns)
                        return "navigate"
                    elif event.value > 0.5:
                        self.selected_game_index = min(len(self.games) - 1, self.selected_game_index + self.game_grid_columns)
                        return "navigate"
                        
        return "none"
    
    def get_selected_game(self) -> Dict[str, Any]:
        """Get the currently selected game"""
        if self.games and 0 <= self.selected_game_index < len(self.games):
            return self.games[self.selected_game_index]
        return None
    
    def run(self):
        """Run the main window loop"""
        self.running = True
        
        while self.running:
            for event in pygame.event.get():
                action = self.handle_input(event)
                if action == "exit":
                    self.running = False
                elif action == "launch":
                    selected_game = self.get_selected_game()
                    if selected_game:
                        return "launch", selected_game
                elif action == "keyboard":
                    return "keyboard", None
                elif action == "menu":
                    return "menu", None
                    
            self.draw()
            self.clock.tick(60)
            
        return "exit", None