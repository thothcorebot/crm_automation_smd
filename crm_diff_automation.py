import pyautogui
import time
import json
import os
import sys
from datetime import datetime

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "diff_config.json")

def upload_sequence(coords, hs_path, sf_path):
    """
    Helper function to execute the upload sequence.
    Used by both Calibration (Self-Driving) and Execution modes.
    """
    # 1. Focus Window (Optional here if already active, but good practice)
    if "COMPARISON_AREA" in coords:
        pyautogui.click(coords["COMPARISON_AREA"])
        time.sleep(0.5)

    # 2. Upload Left
    print("   [Auto] Uploading Left File...")
    pyautogui.click(coords["LEFT_BROWSE"])
    time.sleep(3.0) # Increased wait for slow dialogs
    pyautogui.hotkey('command', 'shift', 'g')
    time.sleep(1.5)
    pyautogui.write(hs_path)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(1)

    # 3. Upload Right
    print("   [Auto] Uploading Right File...")
    pyautogui.click(coords["RIGHT_BROWSE"])
    time.sleep(3.0) # Increased wait for slow dialogs
    pyautogui.hotkey('command', 'shift', 'g')
    time.sleep(1.5)
    pyautogui.write(sf_path)
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(1)

    # 4. Find Difference
    print("   [Auto] Triggering Difference Engine...")
    pyautogui.click(coords["FIND_DIFF_BTN"])

def calibrate_mode(test_files):
    """
    Runs a guided, self-driving calibration.
    Phase 1: Registers main screen buttons.
    Self-Drive: Automatically uploads files to reveal the next screen.
    Phase 2: Registers results screen buttons.
    """
    print("\n--- Self-Driving Calibration Mode ---")
    print("For each step, hover your mouse over the target.")
    print("After Phase 1, the script will AUTOMATICALLY upload files to reveal Phase 2.\n")

    steps_phase_1 = [
        ("COMPARISON_AREA", "Clickable area to focus the comparison window"),
        ("LEFT_BROWSE", "Left 'Browse' button"),
        ("RIGHT_BROWSE", "Right 'Browse' button"),
        ("FIND_DIFF_BTN", "'Find Difference' button")
    ]

    steps_phase_2 = [
        ("EXPORT_BTN", "'Export' button/dropdown"),
        ("SPLIT_VIEW_BTN", "'Split View' option"),
        ("SAVE_BTN", "Final 'Save' button in the system dialog"),
        ("TAB_CLOSE_BTN", "'X' button to close the current tab"),
        ("TAB_NEW_BTN", "'+' button to open a new tab"),
        ("DOCUMENT_MODE_BTN", "'Document Comparison' button (to reset for next run)")
    ]

    coords = {}

    # --- PHASE 1 ---
    print("\n--- PHASE 1: Main Screen ---")
    for key, desc in steps_phase_1:
        print(f"\nTarget: {desc}")
        for i in range(5, 0, -1):
            print(f"{i}...", end=" ", flush=True)
            time.sleep(1)
        
        x, y = pyautogui.position()
        coords[key] = [x, y]
        print(f"Captured: {key} -> ({x}, {y})")
        time.sleep(0.5)

    # --- SELF-DRIVING TRANSITION ---
    print("\n---------------------------------------------------------")
    print("🤖 AUTOPILOT ENGAGED")
    print("Using captured coordinates to transition screens...")
    print("HANDS OFF THE MOUSE.")
    print("---------------------------------------------------------")
    
    # Use the test files to perform the real actions
    # EXPLICITLY using Benchmark for calibration to ensure 'Export' button appears
    hs_test = test_files["Benchmark_Human_Services"]["hs"]
    sf_test = test_files["Benchmark_Human_Services"]["sf"]
    upload_sequence(coords, hs_test, sf_test)

    print("   [Auto] Waiting 5s for results to render...")
    time.sleep(5) 
    print("✅ Screen Transition Complete.")

    # --- PHASE 2 ---
    print("\n--- PHASE 2: Results Screen ---")
    print("Resume positioning your mouse.")
    
    for key, desc in steps_phase_2:
        print(f"\nTarget: {desc}")
        for i in range(5, 0, -1):
            print(f"{i}...", end=" ", flush=True)
            time.sleep(1)
        
        x, y = pyautogui.position()
        coords[key] = [x, y]
        print(f"Captured: {key} -> ({x}, {y})")
        time.sleep(0.5)

    with open(CONFIG_FILE, "w") as f:
        json.dump(coords, f, indent=4)
    
    print(f"\nCalibration saved to {CONFIG_FILE}")


def execution_mode(file_pairs):
    """
    Executes the automation loop using saved coordinates.
    """
    if not os.path.exists(CONFIG_FILE):
        print(f"Error: Configuration file '{CONFIG_FILE}' not found. Run calibration first.")
        return

    with open(CONFIG_FILE, "r") as f:
        coords = json.load(f)

    print("\n--- Execution Mode ---")
    print("Starting automation in 3 seconds... Switch to Diffchecker.")
    time.sleep(3)

    for i, (name, files) in enumerate(file_pairs.items()):
        print(f"\nProcessing: {name}")
        hs_path = files["hs"]
        sf_path = files["sf"]

        # 1-4. Upload Sequence (Reused logic)
        upload_sequence(coords, hs_path, sf_path)
        
        # Wait for processing (adjustable based on file size)
        time.sleep(5) 

        # 5. Export
        print("Exporting...")
        pyautogui.click(coords["EXPORT_BTN"])
        time.sleep(1)
        pyautogui.click(coords["SPLIT_VIEW_BTN"])
        time.sleep(2) # Wait for save dialog

        # 6. Save
        print("Saving...")
        timestamp = datetime.now().strftime("%m%d_%H%M")
        save_name = f"{name}_Comparison_{timestamp}"
        pyautogui.write(save_name)
        time.sleep(0.5)
        pyautogui.click(coords["SAVE_BTN"])
        time.sleep(3) # Wait for download to finish

        # 7. Reset (Close Tab -> New Tab -> Document Mode)
        print("Resetting Loop...")
        pyautogui.click(coords["TAB_CLOSE_BTN"])
        time.sleep(1)
        pyautogui.click(coords["TAB_NEW_BTN"])
        time.sleep(2) # Wait for new tab to load
        
        print("Restoring Upload State...")
        pyautogui.click(coords["DOCUMENT_MODE_BTN"])
        time.sleep(2) # Wait for upload screen

    print("\nAutomation Complete.")


if __name__ == "__main__":
    # Test Data: First 10 Agencies (Throughput Test)
    test_pairs = {
        "Allen_County": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Allen County Board of DD - Urgent Care Utilization_2026-02-10_13-24.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Allen County Board of DD - Urgent Care Utilization_2026-02-10_13-24.pdf"
        },
        "Benchmark_Human_Services": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Benchmark Human Services (All Regions) - Urgent Care Utilization_2026-02-10_13-00.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Benchmark Human Services (All Regions) - Urgent Care Utilization_2026-02-10_13-00.pdf"
        },
        "CP_of_NYS": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/CP of NYS-Grant Participants - Urgent Care Utilization_2026-02-10_13-03.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/CP of NYS-Grant Participants - Urgent Care Utilization_2026-02-10_13-03.pdf"
        },
        "Cuyahoga_County": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Cuyahoga County Board of DD - Urgent Care Utilization_2026-02-10_13-27.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Cuyahoga County Board of DD - Urgent Care Utilization_2026-02-10_13-27.pdf"
        },
        "DC_DDS": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/DC DDS - Overall - Urgent Care Utilization_2026-02-10_13-06.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/DC DDS - Overall - Urgent Care Utilization_2026-02-10_13-06.pdf"
        },
        "Echoing_Hills": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Echoing Hills Urgent Care Utilization_2026-02-10_13-09.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Echoing Hills Urgent Care Utilization_2026-02-10_13-09.pdf"
        },
        "Franklin_County": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Franklin County Board of DD - Urgent Care Utilization_2026-02-10_13-30.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Franklin County Board of DD - Urgent Care Utilization_2026-02-10_13-30.pdf"
        },
        "Hamilton_County": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Hamilton County Board of DD - Urgent Care Utilization_2026-02-10_13-33.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Hamilton County Board of DD - Urgent Care Utilization_2026-02-10_13-33.pdf"
        },
        "Hands_of_Heartland": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Hands of Heartland - All Regions_2026-02-10_13-12.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Hands of Heartland - All Regions_2026-02-10_13-12.pdf"
        },
        "Lorain_County": {
            "hs": "/Users/claw/Downloads/Original Reports/HubSpot/Lorain County Board of DD - Urgent Care Utilization_2026-02-10_13-36.pdf",
            "sf": "/Users/claw/Downloads/Original Reports/SalesForce/Lorain County Board of DD - Urgent Care Utilization_2026-02-10_13-36.pdf"
        }
    }

    # CLI Argument Logic
    if len(sys.argv) > 1 and sys.argv[1] == "calibrate":
        # Using Benchmark for calibration to ensure 'Export' button appears
        calibrate_mode(test_pairs)
    else:
        execution_mode(test_pairs)
