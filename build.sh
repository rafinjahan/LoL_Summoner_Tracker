#!/bin/bash
echo "===================================="
echo "Building LoL Summoner Tracker .exe"
echo "===================================="
echo ""

echo "Converting JPEG icon to ICO format..."
python -c "from PIL import Image; img = Image.open('Images/App_Icon.jpeg'); img.save('Images/App_Icon.ico', format='ICO', sizes=[(256, 256)])"

echo ""
echo "Building executable with PyInstaller..."
pyinstaller --clean --noconfirm build_exe.spec

echo ""
echo "===================================="
echo "Build Complete!"
echo "===================================="
echo ""
echo "The executable is located at:"
echo "dist/LoL_Summoner_Tracker.exe"
echo ""
