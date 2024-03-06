import subprocess
import pygetwindow as gw
import pyautogui as gui
import clipboard
import re
import time
import random

# Settings
browser = "Firefox Developer Edition"

def get_page_text():
    gui.hotkey("ctrl", "a")   # Send Ctrl+A to select all text in the window
    gui.hotkey("ctrl", "c")   # Send Ctrl+C to copy the selected text to the clipboard
    return clipboard.paste()  # Retrieve the copied text from the clipboard

def refresh_page():
    gui.hotkey('ctrl', 'r')   # Send Ctrl+R to refresh page
    time.sleep(10)            # Wait for page refresh

# Update checked.txt to only contain RFQ IDs that are currently on the page
def remove_old_checked_rfqs(current_rfqs):

    # Get checked RFQs from the file as a set
    with open("checked.txt", "r") as checked_file:
        checked_rfqs = set(line.strip() for line in checked_file)

        # Filter out RFQs that are not currently on the page
        current_checked_rfqs = [rfq for rfq in checked_rfqs if rfq in current_rfqs]

        # Write the current checked RFQs back to the file
        with open('checked.txt', 'w') as checked_file:
            checked_file.write('\n'.join(current_checked_rfqs))

# Get new active RFQs that have not already been checked
def get_new_rfqs(page_text):
    # Regex pattern: "RFQ" followed by 7 digits
    pattern = r"RFQ\d{7}"

    # Regex pattern: "RFQ" followed by 7 digits and "Cancelled" with whitespace in between
    cancelled_pattern = r"RFQ\d{7}\s+Cancelled"

    # Get current RFQs from the page
    current_rfqs = re.findall(pattern, page_text)

    # Get cancelled RFQs from the page
    cancelled_rfqs = re.findall(cancelled_pattern, page_text)

    # Create a set of the cancelled RFQs to omit
    rfq_to_omit = set(re.findall(pattern, '\n'.join(cancelled_rfqs)))

    # Update checked RFQs to remove outdated RFQs
    remove_old_checked_rfqs(current_rfqs)

    # Get the RFQ numbers from the checked RFQ file as a set
    with open("checked.txt", "r") as checked_file:
        checked_rfqs = set(line.strip() for line in checked_file)

    # Filter current_rfqs to exclude RFQs present in rfq_to_omit and checked_rfqs
    return [rfq for rfq in current_rfqs if rfq not in rfq_to_omit and rfq not in checked_rfqs]

def get_rfq_data(rfq):
    clipboard.copy(rfq)       # Copy the search string to the clipboard
    gui.hotkey("ctrl", "f")   # Send Ctrl+F to open the Find dialog
    time.sleep(2)             # Wait for the Find dialog to appear
    gui.hotkey("ctrl", "v")   # Send Ctrl+V to paste the search string into the Find input field
    time.sleep(2)             # Wait to allow Firefox to perform the search
    gui.press("esc")          # Send Esc to close the Find dialog
    gui.press("enter")        # Send Enter to open the link of the found string
    time.sleep(15)            # Wait for page to load

    # Get RFQ data
    data = subprocess.run(['python', 'get_rfq.py'], capture_output=True, text=True)

    gui.hotkey("alt", "left") # Send Alt+LeftArrow to return to the RFQ list
    return data.stdout        # Return RFQ data

def main():
    init_time = time.time()   # Set initial time
    
    while True:
        current_time = time.time()      # Get current time
        browser_window = gw.getWindowsWithTitle(browser)[0] # Get the browser window by its title
        browser_window.activate()       # Activate the brwoser window
        page_text = get_page_text()     # Retrieve page text

        # If window is on the right page
        if "47QSMA20D08QF" in page_text: 
            refresh_page()              # Refresh page to keep log in session alive
        else:
            print("Login required")     # Else, prompt for intervention
            break                       # Kill script

        # If 15 minutes have passed
        if current_time - init_time >= 15 * 60:
            init_time = current_time            # Set new initial time for next loop 
            new_rfqs = get_new_rfqs(page_text)  # Get new RFQs

            # If there are new RFQs
            if new_rfqs:
                # Open file of checked RFQs in append mode
                with open("checked.txt", "a") as file:
                    for rfq in new_rfqs:

                        # Get part numbers of each RFQ
                        rfq_data = get_rfq_data(rfq)    

                        # Process RFQ data
                        with open(rfq+".txt", "w") as rfq_file:
                            rfq_file.write(rfq_data)

                        # Write checked RFQ to checked file
                        file.write("\n" + rfq)          
            else:
                print("No new RFQs")
                
        # Sleep for a 5 minutes and a random duration between 0 to 30 seconds
        time.sleep(300 + random.randint(0, 30))

if __name__ == "__main__":
    main()