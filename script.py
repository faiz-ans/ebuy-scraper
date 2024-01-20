import pygetwindow as gw
import pyautogui as gui
import clipboard
import re
import time
import random

# Setings
browser = "Firefox Developer Edition"

def get_page_text():
    gui.hotkey("ctrl", "a")   # Send Ctrl+A to select all text in the window
    gui.hotkey("ctrl", "c")   # Send Ctrl+C to copy the selected text to the clipboard
    return clipboard.paste()  # Retrieve the copied text from the clipboard

def refresh_page():
    gui.hotkey('ctrl', 'r')   # Send Ctrl+R to refresh page
    time.sleep(10)            # Wait for page refresh

def get_new_rfqs(page_text):
    # Regex pattern: "RFQ" followed by 7 digits
    pattern = r"RFQ\d{7}"

    # Regex pattern: "RFQ" followed by 7 digits and "Cancelled" with whitespace in between
    cancelled_pattern = r"RFQ\d{7}\s+Cancelled"

    # Find all matching substrings using the regex pattern
    rfq_matches = re.findall(pattern, page_text)

    # Find all matching substrings using the regex pattern
    rfq_cancelled_matches = re.findall(cancelled_pattern, page_text)

    # Create a set of RFQ strings to omit
    rfq_to_omit = set(re.findall(pattern, '\n'.join(rfq_cancelled_matches)))

    # Get the RFQ numbers from the checked RFQ file as a set
    with open("checked.txt", "r") as checked_file:
        checked_rfq_numbers = set(line.strip() for line in checked_file)

    # Filter rfq_matches to exclude RFQs present in rfq_to_omit and checked_rfq_numbers
    return [rfq for rfq in rfq_matches if rfq not in rfq_to_omit and rfq not in checked_rfq_numbers]

def check_rfq(rfq):
    clipboard.copy(rfq)       # Copy the search string to the clipboard
    gui.hotkey("ctrl", "f")   # Send Ctrl+F to open the Find dialog
    time.sleep(2)             # Wait for the Find dialog to appear
    gui.hotkey("ctrl", "v")   # Send Ctrl+V to paste the search string into the Find input field
    time.sleep(2)             # Wait to allow Firefox to perform the search
    gui.press("esc")          # Send Esc to close the Find dialog
    gui.press("enter")        # Send Enter to open the link of the found string
    time.sleep(15)            # Wait for page to load
    #                         # Logic to look for Part/Item Number
    gui.hotkey("alt", "left") # Send Alt+LeftArrow to return to the RFQ list

def main():
    init_time = time.time()   # Set initial time
    
    while True:
        current_time = time.time()  #
        browser_window = gw.getWindowsWithTitle(browser)[0] # Get the browser window by its title
        browser_window.activate()   # Activate the brwoser window
        page_text = get_page_text() # Retrieve page text

        # If window is on the right page
        if "47QSMA20D08QF" in page_text: 
            refresh_page()          # Refresh page to keep log in session alive
        else:
            print("Login required") # Else, prompt for intervention
            break                   # Kill script

        # If 15 minutes have passed
        if current_time - init_time >= 15 * 60:
            init_time = current_time            # Set new initial time for next loop
            new_rfqs = get_new_rfqs(page_text)  # Get new RFQs

            # If there are new RFQs
            if new_rfqs:
                print(new_rfqs)
                # Open file of checked RFQs in append mode
                with open("checked.txt", "a") as file:
                    for rfq in new_rfqs:
                        check_rfq(rfq)          # Get part numbers of each RFQ 
                        file.write(rfq + "\n")  # Write checked RFQ to checked file
            else:
                print("No new RFQs")
                
        # Sleep for a 5 minutes and a random duration between 0 to 30 seconds
        time.sleep(300 + random.randint(0, 30))

if __name__ == "__main__":
    main()