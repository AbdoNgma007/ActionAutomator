@ECHO OFF
cd "D:\My Projects\Desktop\ActionAutomator"
pyinstaller --onefile --windowed --add-data="assets;assets" --hidden-import=win32timezone --distpath="action_automator" --clean --upx-dir="D:\My Projects\upx-4.2.4-win64" --icon="D:\My Projects\Desktop\ActionAutomator\assets\img\icon.ico" --name="ActionAutomator" main.py