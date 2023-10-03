import pygetwindow as gw
import pyautogui
import clipboard
import re
import time
import random

def get_page_text():
    # Send Ctrl+A to select all text in the window
    pyautogui.hotkey("ctrl", "a")

    # Send Ctrl+C to copy the selected text to the clipboard
    pyautogui.hotkey("ctrl", "c")

    # Retrieve the copied text from the clipboard
    return clipboard.paste()

def refresh_page():
    # Send Ctrl+R to refresh page
    pyautogui.hotkey('ctrl', 'r')

    # Wait for page refresh
    time.sleep(10)

def get_new_rfqs(page_text):
    # Regular expression pattern to match "RFQ" followed by 7 digits
    pattern = r"RFQ\d{7}"

    # Regular expression pattern to match "RFQ" followed by 7 digits and "Cancelled" with whitespace in between
    cancelled_pattern = r"RFQ\d{7}\s+Cancelled"

    # Find all matching substrings using the regular expression pattern
    rfq_matches = re.findall(pattern, page_text)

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

    # Send Ctrl+F to open the Find dialog
    pyautogui.hotkey("ctrl", "f")

    # Wait for the Find dialog to appear (you may need to adjust the delay)
    time.sleep(2)

    # Send Ctrl+V to paste the search string into the Find input field
    pyautogui.hotkey("ctrl", "v")

    # Wait for a moment to allow Firefox to perform the search
    time.sleep(2)

    # Send Esc to close the Find dialog
    pyautogui.press("esc")

    # Send Enter to open the link of the found string (assuming it's a link)
    pyautogui.press("enter")

    # Wait for page to load
    time.sleep(15)

    # Logic to look for Part/Item Number


    # Send Alt+LeftArrow to return to the RFQ list
    pyautogui.hotkey("alt", "left")

def main():
    # Set initial time
    last_15_minute_action_time = time.time()
    
    while True:
        current_time = time.time()

        # Find the Firefox window by its title or other properties
        browser_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

        # Activate the Firefox window
        browser_window.activate()

        # Retrieve page text
        page_text = get_page_text()

        # If window is on the right page
        if "47QSMA20D08QF" in page_text:
            # Refresh page to keep log in session alive
            refresh_page()
        else:
            # Else prompt for intervention
            print("Login required")
            break
        '''
        # If 15 minutes have passed
        if current_time - last_15_minute_action_time >= 15 * 60:
            last_15_minute_action_time = current_time

            # Get new RFQs
            new_rfqs = get_new_rfqs(page_text)

            # If there are new RFQs
            if new_rfqs:
                print(new_rfqs)
                with open("checked.txt", "a") as file:
                    for rfq in new_rfqs:
                        # Get part numbers of each RFQ 
                        check_rfq(rfq)

                        # Write checked RFQ to checked file
                        file.write(rfq + "\n")
            else:
                print("No new RFQs")
        '''
        # Sleep for a 2 minutes and a random duration between 0 to 30 seconds
        random_delay = random.randint(0, 30)
        time.sleep(120 + random_delay)

if __name__ == "__main__":
    main()