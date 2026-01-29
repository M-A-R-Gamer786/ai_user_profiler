# startup.py
import os
import sys
import shutil

# Location of Python script
SCRIPT_PATH = os.path.abspath("ui/tray_app.py")

# User startup folder
STARTUP_FOLDER = os.path.join(
    os.getenv("APPDATA"), r"Microsoft\Windows\Start Menu\Programs\Startup"
)

# Shortcut path
SHORTCUT_PATH = os.path.join(STARTUP_FOLDER, "BehaviorAuth.lnk")

# Create shortcut using winshell
try:
    import winshell
    import pythoncom
    from win32com.client import Dispatch

    shell = Dispatch('WScript.Shell')
    shortcut = shell.CreateShortCut(SHORTCUT_PATH)
    shortcut.Targetpath = sys.executable
    shortcut.Arguments = f'"{SCRIPT_PATH}"'
    shortcut.WorkingDirectory = os.path.dirname(SCRIPT_PATH)
    shortcut.IconLocation = SCRIPT_PATH
    shortcut.save()
    print(f"Startup shortcut created at {SHORTCUT_PATH}")
except ImportError:
    print("Install pywin32: pip install pywin32")
    print("Or manually add tray_app.py to your startup folder")
