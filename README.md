# D1-Game - Diablo 1 Mobile 🎮

A mobile port of Diablo 1 using DevilutionX, built with Flutter for Android. This is a complete, self-contained APK that includes all necessary game assets.

![Platform](https://img.shields.io/badge/Platform-Android-green.svg)
![Flutter](https://img.shields.io/badge/Flutter-3.x-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- 🎮 **Classic Diablo 1 Gameplay** - Experience the legendary action RPG on your Android device
- 📱 **Mobile-Optimized** - Touch controls and responsive UI for phones and tablets
- 🎨 **Enhanced Graphics** - DevilutionX improvements including widescreen support
- 🔧 **Bug Fixes** - Engine improvements and quality of life features
- 📦 **Self-Contained** - All game assets bundled in a single APK
- ⚖️ **Physics-Based** - Integrated Polytension spatial physics engine.
- 💾 **Save System** - Progress automatically saved to your device

## Requirements

- Android 5.0 (Lollipop) or higher
- 200MB+ free storage space
- Original Diablo 1 installation (for DIABDAT.MPQ)
- 2GB RAM recommended

## Installation

### Option 1: Direct APK Installation

1. Download the latest APK from [Releases](https://github.com/yourusername/D1-game/releases)
2. Enable "Install from Unknown Sources" in your device settings
3. Install the APK
4. Launch the game!

### Option 2: From GitHub

```bash
git clone https://github.com/yourusername/D1-game.git
cd D1-game
flutter pub get
flutter build apk --release
```

Transfer `build/app/outputs/flutter-apk/app-release.apk` to your phone and install.

## Setup

### Getting Diablo 1 Assets

You need the original Diablo 1 data file:

1. **From Original Game:**
   - Locate `DIABDAT.MPQ` in your Diablo installation folder
   - Copy it to the app's storage directory

2. **From GOG:**
   - Extract `DIABDAT.MPQ` from the GOG installer
   - Place it in the app's storage

3. **From Shareware:**
   - Download `spawn.mpq` from the shareware version
   - Use it for the shareware portion

### First Launch

When you first launch the app:
1. The app will check for Diablo assets
2. If found, it will automatically load them
3. If not found, follow the setup instructions

## Controls

- **Swipe** - Move character
- **Tap** - Attack
- **Double-tap** - Cast spells
- **Hold** - Use items
- **Menu** - Access settings and options

## Building from Source

### Quick Build

```bash
flutter pub get
flutter build apk --release
```

### Release Build with Obfuscation

```bash
flutter build apk --release --obfuscate --split-debug-info=build/app/release/split-debug-info
```

### Custom Build with Assets

```bash
# Copy your DIABDAT.MPQ to assets folder
cp DIABDAT.MPQ assets/

# Build with bundled assets
flutter build apk --release
```

## Project Structure

```
D1-game/
├── android/              # Android native code
├── ios/                  # iOS native code
├── lib/
│   ├── main.dart        # App entry point
│   └── services/        # Game services
│       └── game_launcher.dart
├── assets/              # Game assets (DIABDAT.MPQ)
├── pubspec.yaml         # Dependencies
├── README.md            # This file
├── CHANGELOG.md         # Version history
└── .github/             # GitHub configuration
    ├── workflows/       # CI/CD pipelines
    ├── ISSUE_TEMPLATE/  # Issue templates
    └── PULL_REQUEST_TEMPLATE.md
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) for details.

## License

This project uses the original Diablo 1 assets which are owned by Blizzard Entertainment.

This is a fan project and is not affiliated with or endorsed by Blizzard Entertainment.

## Support

- [DevilutionX GitHub](https://github.com/diasurgical/devilutionX)
- [DevilutionX Discord](https://discord.gg/devilutionx)
- [Issue Tracker](https://github.com/yourusername/D1-game/issues)

## Credits

- **DevilutionX Team** - For the amazing Diablo port
- **Flutter Team** - For the amazing framework
- **Blizzard Entertainment** - For creating Diablo

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history.

---

**Note:** This is a fan project. Diablo is a trademark of Blizzard Entertainment.
