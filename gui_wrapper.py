import sys
import os
import importlib

# 1. Point to your active script folder workspace
GUI_FOLDER_DIR = r'D:\Atomberg\EXISTING_SCRIPTS'

if GUI_FOLDER_DIR not in sys.path:
    sys.path.append(GUI_FOLDER_DIR)

# 2. Import and update module cache directly
import simlab_gui
importlib.reload(simlab_gui)

# 3. Fire the custom launch loop
simlab_gui.launch_gui()