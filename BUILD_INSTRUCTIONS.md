# LoL Summoner Tracker - Build Instructions

## 🔨 Building the Executable

### For Windows Users:

1. **Install PyInstaller** (if not already installed):
   ```bash
   pip install pyinstaller pillow
   ```

2. **Run the build script**:
   - Double-click `build.bat`, OR
   - Run in Command Prompt:
     ```bash
     build.bat
     ```

3. **Find your executable**:
   - Location: `dist/LoL_Summoner_Tracker.exe`
   - This is a standalone file - share it with anyone!

### For Linux/Mac Users:

1. **Install PyInstaller**:
   ```bash
   pip install pyinstaller pillow
   ```

2. **Run the build script**:
   ```bash
   ./build.sh
   ```

3. **Find your executable**:
   - Location: `dist/LoL_Summoner_Tracker`

---

## 📦 Creating an Installer (Windows Only)

### Prerequisites:

1. **Download Inno Setup**: https://jrsoftware.org/isdl.php
2. **Install Inno Setup** on your Windows machine

### Steps:

1. **Build the .exe first** (see above)
2. **Open Inno Setup Compiler**
3. **Load the script**: File → Open → `installer_script.iss`
4. **Compile**: Build → Compile
5. **Find your installer**: `installer_output/LoL_Summoner_Tracker_Setup.exe`

### What the Installer Does:

- ✅ Installs the app to Program Files
- ✅ Creates Start Menu shortcut
- ✅ Optional Desktop shortcut
- ✅ Professional uninstaller
- ✅ Looks like any other Windows app installer

---

## 📋 Distribution Options

### Option 1: Share the Executable

- Just send `LoL_Summoner_Tracker.exe`
- User double-clicks to run
- No installation needed

### Option 2: Share the Installer

- Send `LoL_Summoner_Tracker_Setup.exe`
- User runs installer
- App appears in Start Menu

### Option 3: Upload to GitHub

- Create a GitHub Release
- Upload the .exe or installer
- Users download from GitHub

---

## 🚀 Quick Start for End Users

**After downloading:**

1. Run `LoL_Summoner_Tracker.exe` (or the installer)
2. The tracker window appears
3. In League of Legends settings, set to **Borderless Windowed Mode**
4. Use the tracker during your game!

---

## 🛠️ Customization

**To change the app name/version:**

- Edit `installer_script.iss`
- Update `MyAppName` and `MyAppVersion`

**To change the icon:**

- Replace `Images/App_Icon.jpeg`
- Rebuild

---

## ❓ Troubleshooting

**"Module not found" error:**

```bash
pip install pillow pyinstaller
```

**Inno Setup not working:**

- Make sure you built the .exe first
- Check that `dist/LoL_Summoner_Tracker.exe` exists

**Icon not showing:**

- The build script converts JPEG to ICO automatically
- If it fails, manually convert your icon to .ico format
