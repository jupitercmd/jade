# Jade - PC Gaming Console

Jade is an application that transforms your Windows PC into a gaming console with full controller support and a unified game launcher for major platforms.

## Features

1. **Full Controller Support on Windows Desktop**
   - Joystick, D-Pad, or Touchpad (on DualSense) to move cursor
   - Cross/A to click
   - Circle/B to right click
   - Square/X to open keyboard
   - Start/Menu buttons for system controls

2. **Jade Launcher**
   - Menu of all owned games across major storefronts/launchers
   - Clean controller-friendly interface
   - Button to open Steam Big Picture mode
   - Game metadata display (titles, platforms, last played dates)
   - Thumbnail previews for games

## Supported Platforms

- Steam
- Epic Games Store
- GOG Galaxy
- Local games (scanned from predefined directories)
- (Future support for: Origin, Ubisoft Connect, Microsoft Store, itch.io)

## Installation

1. Make sure you have Python 3.7+ installed
2. Navigate to the jade directory
3. Run the setup script:
   ```
   python setup.py
   ```

## Running Jade

1. After setup, run:
   ```
   python jade.py
   ```

2. Connect your controller and enjoy!

## Project Structure

```
jade/
├── jade.py                 # Main application entry point
├── setup.py                # Setup script for dependencies
├── requirements.txt        # Required Python packages
├── config/
│   ├── config.json         # Application configuration
│   └── controller_mappings.json # Controller mapping configurations
├── core/
│   ├── __init__.py
│   ├── controller_manager.py # Controller input handling
│   ├── desktop_integration.py # Windows desktop integration
│   └── launcher_core.py     # Core launcher functionality
├── platforms/
│   ├── __init__.py
│   ├── steam.py            # Steam integration
│   ├── epic_games.py       # Epic Games integration
│   ├── gog.py              # GOG Galaxy integration
│   └── local_games.py      # Local game detection
├── ui/
│   ├── __init__.py
│   ├── main_window.py      # Main launcher UI
│   └── game_grid.py        # Game grid display
├── utils/
│   ├── __init__.py
│   ├── logger.py           # Logging utilities
│   └── game_utils.py       # Game-related utilities
└── resources/
    ├── icons/              # Game icons and app icons
    └── themes/             # UI themes
```

## Controller Support

Jade supports various controller types:
- Xbox One/Series controllers
- PlayStation DualSense/Dualshock controllers
- Nintendo Switch Pro controllers
- Generic HID devices

Controller mappings are configurable in the `config/controller_mappings.json` file.

## Configuration

The application can be configured through `config/config.json`:
- Controller sensitivity and deadzone settings
- Platform-specific options (Steam API key, etc.)
- Launcher settings (auto-update, hidden games visibility)

## Development

To contribute to Jade:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, please open an issue on the GitHub repository or contact the developers.

## Acknowledgments

- Thanks to the Pygame community for excellent controller support
- Special thanks to all contributors who helped make Jade better