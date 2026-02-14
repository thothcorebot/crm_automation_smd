import pyautogui
import time
import os
import sys
import json

# ==========================================
# CONFIGURATION
# ==========================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "app_config.json")
LEDGER_PATH = os.path.join(BASE_DIR, "results/mapping_ledger.json")

# THE SOURCE PATHS
PATHS = {
    "darwin": {
        "hs": "/Users/claw/Downloads/Original Reports/HubSpot/",
        "sf": "/Users/claw/Downloads/Original Reports/SalesForce/"
    }
}

def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r') as f:
            return json.load(f)
    return None

def focus_app():
    if sys.platform == "darwin":
        os.system("osascript -e 'tell application \"Diffchecker\" to activate'")
    time.sleep(1)

def run_single_agency(hs_path, sf_path, agency_name, coords):
    print(f"Processing Agency: {agency_name}")
    focus_app()
    
    # 1. Upload HubSpot (Left)
    print("Uploading HubSpot file...")
    pyautogui.click(coords["HUBSPOT_BROWSE"])
    time.sleep(1.5)
    if sys.platform == "darwin":
        pyautogui.hotkey('command', 'shift', 'g')
        time.sleep(1)
    pyautogui.write(hs_path) # PASTE FULL PATH
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.press('enter') # Confirm in dialog
    
    # 2. Upload SalesForce (Right)
    print("Uploading SalesForce file...")
    time.sleep(1)
    pyautogui.click(coords["SALESFORCE_BROWSE"])
    time.sleep(1.5)
    if sys.platform == "darwin":
        pyautogui.hotkey('command', 'shift', 'g')
        time.sleep(1)
    pyautogui.write(sf_path) # PASTE FULL PATH
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.press('enter') # Confirm in dialog
    
    # 3. Trigger Comparison
    print("Triggering Find Difference...")
    time.sleep(1)
    pyautogui.click(coords["FIND_DIFF_BTN"])
    print("Generating report (10s)...")
    time.sleep(10) 
    
    # 4. Export Selection
    print("Opening Export menu...")
    pyautogui.click(coords["EXPORT_DROPDOWN"])
    time.sleep(1.5)
    
    # Attempt Split View click
    print("Selecting Split View...")
    pyautogui.click(coords["SPLIT_VIEW_BTN"])
    time.sleep(2)
    
    # 5. Save Dialog & Filename Injection
    save_name = f"{agency_name}_complete"
    print(f"Entering file name: {save_name}")
    pyautogui.write(save_name) # TYPE THE NAME
    time.sleep(1)
    
    # Finalize save
    print("Clicking Save...")
    pyautogui.click(coords["SAVE_BTN_DIALOG"])
    print(f"Report saved: {save_name}")
    
    # 6. Reset for next process
    time.sleep(3)
    print("Resetting UI...")
    pyautogui.click(coords["EXIT_DIFF_X"])
    time.sleep(2)

def main(limit=1):
    coords = load_config()
    if not coords:
        print("Error: Application coordinates not found. Run setup script first.")
        return

    current_os = sys.platform
    hs_base = PATHS[current_os]["hs"]
    sf_base = PATHS[current_os]["sf"]

    with open(LEDGER_PATH, 'r') as f:
        data = json.load(f)
    
    matches = data.get("matches", {})
    count = 0
    
    for key, info in matches.items():
        if count >= limit: break
        
        hs_file = list(info['hs'].values())[0][0]
        sf_file = list(info['sf'].values())[0][0]
        
        hs_full = os.path.join(hs_base, hs_file)
        sf_full = os.path.join(sf_base, sf_file)
        
        run_single_agency(hs_full, sf_full, key, coords)
        count += 1
    
    print(f"\nAutomation Complete. {count} agencies processed.")

if __name__ == "__main__":
    main(limit=1)
