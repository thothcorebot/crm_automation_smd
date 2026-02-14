import pyautogui
import time
import os

# ==========================================
# COORDINATES (Calibrated 2026-02-13)
# ==========================================
HUBSPOT_BROWSE = (293, 539)
SALESFORCE_BROWSE = (778, 544)
FIND_DIFF_BTN = (556, 958)
EXPORT_DROPDOWN = (888, 184)
SPLIT_VIEW_BTN = (864, 249)
SAVE_BTN_DIALOG = (608, 567)  # The final 'Save' in macOS dialog
CLOSE_DIFF_X = (30, 184)      # Placeholder: Coordinate to close/reset the current diff

# ==========================================
# EXECUTION LOGIC
# ==========================================

def focus_app():
    os.system("osascript -e 'tell application \"Diffchecker\" to activate'")
    time.sleep(1)

def upload_file(browse_point, file_path):
    pyautogui.click(browse_point)
    time.sleep(1.5)
    pyautogui.hotkey('command', 'shift', 'g')
    time.sleep(1)
    pyautogui.write(file_path)
    pyautogui.press('enter')
    time.sleep(1)
    pyautogui.press('enter') 
    time.sleep(1)

def run_diff_and_export(agency_name):
    # 1. Trigger Diff
    pyautogui.click(FIND_DIFF_BTN)
    print(f"Processing {agency_name}...")
    time.sleep(12) # Buffer for heavy PDF rendering
    
    # 2. Export Sequence
    pyautogui.click(EXPORT_DROPDOWN)
    time.sleep(1.5)
    pyautogui.click(SPLIT_VIEW_BTN)
    time.sleep(2) # Wait for Save Dialog
    
    # 3. Handle Save Dialog
    # The name is entered automatically because the dialog highlights the name field by default
    save_name = f"{agency_name}_complete"
    pyautogui.write(save_name)
    time.sleep(0.5)
    pyautogui.click(SAVE_BTN_DIALOG)
    print(f"Saved: {save_name}.pdf")
    time.sleep(2)

def reset_for_next():
    """
    Protocol to clear the current session and return to the main upload screen.
    On Mac, usually Cmd+W closes a tab or clicking a specific 'X'.
    """
    print("🔄 Resetting for next agency...")
    # Attempting common reset: click the Diffchecker logo or a back button
    # If there is a specific 'X' to close the diff, we use those coordinates.
    # For now, let's try Cmd+W which often works in desktop wrappers.
    pyautogui.hotkey('command', 'w') 
    time.sleep(2)

def execute_strike(hs_file, sf_file, agency_name):
    focus_app()
    
    # 1. Upload HubSpot (Left)
    print("Uploading HubSpot file...")
    upload_file(HUBSPOT_BROWSE, hs_file)
    
    # 2. Upload SalesForce (Right)
    print("Uploading SalesForce file...")
    upload_file(SALESFORCE_BROWSE, sf_file)
    
    # 3. Run Diff
    run_diff_and_export(agency_name)
    reset_for_next()

if __name__ == "__main__":
    # TARGET: Benchmark Human Services
    HS = "/Users/claw/Downloads/Original Reports/HubSpot/Benchmark Human Services (All Regions) - Urgent Care Utilization_2026-02-10_13-00.pdf"
    SF = "/Users/claw/Downloads/Original Reports/SalesForce/Benchmark Human Services (All Regions) - Urgent Care Utilization_2026-02-10_13-00.pdf"
    
    execute_strike(HS, SF, "Benchmark_Human_Services")
