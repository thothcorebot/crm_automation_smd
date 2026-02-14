import pyautogui
import time
import json
import os
import sys

# ==========================================
# CONFIGURATION
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "app_config.json")

def setup_phase_1():
    """Initial screen coordinate registration."""
    points = {}
    targets = [
        ("HUBSPOT_BROWSE", "the HubSpot (Left) Browse button"),
        ("SALESFORCE_BROWSE", "the SalesForce (Right) Browse button"),
        ("FIND_DIFF_BTN", "the 'Find Difference' button")
    ]

    print("\n🔱 PHASE 1: INITIAL SCREEN SETUP 🔱")
    for key, description in targets:
        print(f"⌛ Hover over {description} in 5s...")
        time.sleep(5)
        pos = pyautogui.position()
        points[key] = (pos.x, pos.y)
        print(f"✅ Registered: {pos}")

    return points

def setup_phase_2(current_points):
    """Results screen coordinate registration."""
    targets = [
        ("EXPORT_DROPDOWN", "the 'Export' dropdown (top right)", 5),
        ("SPLIT_VIEW_BTN", "the 'Split View' option in the export menu", 5),
        ("SAVE_BTN_DIALOG", "the final 'Save' button in the file dialog", 10),
        ("EXIT_DIFF_X", "the 'X' or 'Back' button to reset for the next file", 10)
    ]

    print("\n🔱 PHASE 2: RESULTS SCREEN SETUP 🔱")
    for key, description, wait_time in targets:
        print(f"⌛ Hover over {description}. Registering in {wait_time}s...")
        time.sleep(wait_time)
        pos = pyautogui.position()
        current_points[key] = (pos.x, pos.y)
        print(f"✅ Registered: {pos}")

    with open(CONFIG_PATH, 'w') as f:
        json.dump(current_points, f, indent=4)
    return current_points

if __name__ == "__main__":
    print("\n--- CRM AUTOMATION CALIBRATION ---")
    
    # 1. Phase 1
    config = setup_phase_1()
    
    # 2. The Manual Bridge
    print("\n🛑 PAUSED FOR MANUAL UPLOAD 🛑")
    print("1. Go to Diffchecker.")
    print("2. Manually upload TWO files (e.g. Allen County or Benchmark).")
    print("3. Click 'Find Difference'.")
    print("4. Wait for the Red/Green highlights to appear.")
    input("\n👉 Press ENTER in this terminal when the Results Screen is ready...")
    
    # 3. Phase 2
    setup_phase_2(config)
    
    print("\n✨ SETUP COMPLETE. Run 'crm_pdf_batch_engine.py' to launch automation.")
