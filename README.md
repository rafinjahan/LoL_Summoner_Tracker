# LoL Summoner Tracker

A lightweight, overlay-compatible League of Legends summoner spell cooldown
tracker. Track enemy summoner spells during your games with an easy-to-use
interface.

![App Screenshot](https://via.placeholder.com/600x400?text=LoL+Summoner+Tracker+Screenshot)

## ✨ Features

- 🎯 **Track 5 Enemy Champions** - Monitor all enemy summoner spells in one
  place
- ⏱️ **Real-Time Countdowns** - Click to start cooldown timers automatically
- 🖼️ **Visual Spell Icons** - Intuitive image-based interface
- 👁️ **Overlay Mode** - Always-on-top, semi-transparent window for in-game use
- 🎨 **Dimmed Cooldown Indicators** - Clear visual feedback when spells are on
  cooldown
- 🚀 **Lightweight** - Minimal resource usage, won't impact game performance

## 🎮 How to Use

1. **Launch the tracker**
2. **Set League to Borderless Windowed Mode** (Settings → Video → Window Mode →
   Borderless)
3. **Position the tracker** on your screen where you want it
4. **During the game:**
   - Select enemy summoner spells from dropdowns
   - Click the spell icon when an enemy uses it
   - Timer starts automatically showing remaining cooldown
   - Right-click to reset if needed

## 📥 Download & Installation

### Option 1: Download Executable (Recommended)

1. Go to [Releases](../../releases)
2. Download `LoL_Summoner_Tracker.exe`
3. Double-click to run - no installation needed!

### Option 2: Download Installer

1. Go to [Releases](../../releases)
2. Download `LoL_Summoner_Tracker_Setup.exe`
3. Run the installer
4. Launch from Start Menu

### Option 3: Run from Source

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/LoL_Summoner_Tracker.git
cd LoL_Summoner_Tracker

# Install dependencies
pip install pillow

# Run the tracker
python summoner_tracker.py
```

## 🔨 Building from Source

See [BUILD_INSTRUCTIONS.md](BUILD_INSTRUCTIONS.md) for detailed build
instructions.

**Quick build:**

```bash
# Install dependencies
pip install pyinstaller pillow

# Build executable
./build.sh  # Linux/Mac
build.bat   # Windows
```

## 📋 Summoner Spell Cooldowns

The tracker uses standard cooldown times:

- **Flash**: 300s (5 min)
- **Ignite**: 180s (3 min)
- **Teleport**: 360s (6 min)
- **Heal**: 240s (4 min)
- **Ghost**: 210s (3.5 min)
- **Barrier**: 180s (3 min)
- **Exhaust**: 210s (3.5 min)
- **Cleanse**: 210s (3.5 min)
- **Smite**: 90s (1.5 min)
- **Clarity**: 240s (4 min)

_Note: These are base cooldowns. Actual cooldowns may vary with runes and
items._

## 🛠️ Technical Details

- **Built with:** Python, Tkinter
- **Image Processing:** Pillow (PIL)
- **Packaging:** PyInstaller
- **Platform:** Windows (primary), Linux/Mac compatible

## ⚠️ Disclaimer

This is a **manual input tool** that does not read game memory or interact with
League of Legends in any automated way. It complies with Riot Games' third-party
application policies as it requires manual user input for all tracking.

## 📝 License

This project is provided as-is for personal use. League of Legends and all
related assets are property of Riot Games.

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest new features
- Submit pull requests

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Made with ❤️ for the League of Legends community**
