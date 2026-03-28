import pygame
import json
from typing import Dict, Any, Optional

class ControllerManager:
    """Manages controller input handling"""
    
    def __init__(self, config_path: str = "config/controller_mappings.json"):
        self.config_path = config_path
        self.controllers = []
        self.active_controller = None
        self.mappings = self._load_mappings()
        
    def _load_mappings(self) -> Dict[str, Any]:
        """Load controller mappings from configuration"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Return default mappings if config doesn't exist
            return {
                "default": {
                    "xbox": {
                        "left_stick_x": "mouse_x",
                        "left_stick_y": "mouse_y",
                        "d_pad_up": "move_cursor_up",
                        "d_pad_down": "move_cursor_down",
                        "d_pad_left": "move_cursor_left",
                        "d_pad_right": "move_cursor_right",
                        "a": "left_click",
                        "b": "right_click",
                        "x": "open_keyboard",
                        "y": "context_menu"
                    }
                }
            }
    
    def initialize_pygame(self):
        """Initialize pygame for controller support"""
        pygame.init()
        pygame.joystick.init()
        
    def enumerate_controllers(self) -> list:
        """Enumerate all connected controllers"""
        self.controllers = []
        for i in range(pygame.joystick.get_count()):
            joystick = pygame.joystick.Joystick(i)
            joystick.init()
            self.controllers.append({
                'id': i,
                'name': joystick.get_name(),
                'axes': joystick.get_numaxes(),
                'buttons': joystick.get_numbuttons(),
                'hats': joystick.get_numhats()
            })
        return self.controllers
    
    def detect_active_controller(self) -> Optional[Dict[str, Any]]:
        """Detect and return the active controller"""
        if not self.controllers:
            self.enumerate_controllers()
        
        if len(self.controllers) > 0:
            self.active_controller = self.controllers[0]
            return self.active_controller
        
        return None
    
    def handle_input(self, event) -> Optional[Dict[str, Any]]:
        """Handle controller input events"""
        if event.type == pygame.JOYBUTTONDOWN:
            controller_id = event.joy
            button_id = event.button
            
            # Find mapping for this button
            if self.active_controller:
                controller_type = self._detect_controller_type()
                if controller_type in self.mappings["default"]:
                    # Map button to action
                    pass
                    
        elif event.type == pygame.JOYAXISMOTION:
            axis_id = event.axis
            value = event.value
            
            # Handle axis movements for cursor control
            pass
            
        return None
    
    def _detect_controller_type(self) -> str:
        """Detect the type of controller connected"""
        if self.active_controller:
            name = self.active_controller['name'].lower()
            if 'xbox' in name or 'x-input' in name:
                return 'xbox'
            elif 'playstation' in name or 'dualsense' in name or 'ds4' in name:
                return 'playstation'
            else:
                return 'default'
        return 'default'