import pygetwindow as gw
import pyautogui
import clipboard
import re
import time
import random

def refresh_page():
    # Your code for the action to execute every minute
    pyautogui.hotkey('ctrl', 'r')

def get_new_rfqs():
    # Send Ctrl+A to select all text in the window
    pyautogui.hotkey("ctrl", "a")

    # Send Ctrl+C to copy the selected text to the clipboard
    pyautogui.hotkey("ctrl", "c")

    # Retrieve the copied text from the clipboard
    page_text = clipboard.paste()

    # Define a regular expression pattern to match "RFQ" followed by 7 digits
    pattern = r"RFQ\d{7}"

    # Find all matching substrings using the regular expression pattern
    rfq_matches = re.findall(pattern, page_text)

    # Define a regular expression pattern to match "RFQ" followed by 7 digits and "Cancelled" with only whitespace in between
    cancelled_pattern = r"RFQ\d{7}\s+Cancelled"

    # Find all matching substrings using the regular expression pattern
    rfq_cancelled_matches = re.findall(cancelled_pattern, page_text)

    # Create a set of RFQ strings to omit
    rfq_to_omit = set(re.findall(pattern, '\n'.join(rfq_cancelled_matches)))

    # Read the RFQ numbers from the "checked.txt" file and convert to a set
    with open("checked.txt", "r") as checked_file:
        checked_rfq_numbers = set(line.strip() for line in checked_file)

    # Filter rfq_matches to exclude RFQs present in rfq_to_omit and checked_rfq_numbers
    return [rfq for rfq in rfq_matches if rfq not in rfq_to_omit and rfq not in checked_rfq_numbers]

def check_rfq(rfq):
    # Copy the search string to the clipboard
    clipboard.copy(rfq)

    # Simulate Ctrl+F to open the Find dialog
    pyautogui.hotkey("ctrl", "f")

    # Wait for the Find dialog to appear (you may need to adjust the delay)
    time.sleep(2)

    # Simulate Ctrl+V to paste the search string into the Find input field
    pyautogui.hotkey("ctrl", "v")

    # Wait for a moment to allow Firefox to perform the search
    time.sleep(2)

    # Simulate Esc to close the Find dialog
    pyautogui.press("esc")

    # Simulate Enter to open the link of the found string (assuming it's a link)
    pyautogui.press("enter")

def main():
    # Find the Firefox window by its title or other properties
    firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

    # Activate the Firefox window
    firefox_window.activate()

    # Set initial time
    last_15_minute_action_time = time.time()
    
    while True:
        current_time = time.time()

        # Execute the action every minute with a random delay
        refresh_page()

        # Check if 15 minutes have passed to execute the 15-minute action
        if current_time - last_15_minute_action_time >= 15 * 60:
            last_15_minute_action_time = current_time

            # Get new RFQs
            new_rfqs = get_new_rfqs()

            # If there are new RFQs
            if new_rfqs:
                for rfq in new_rfqs:
                    check_rfq(rfq)

        # Sleep for a random duration between 0 to 30 seconds
        random_delay = random.randint(0, 30)
        time.sleep(60 + random_delay)

if __name__ == "__main__":
    main()