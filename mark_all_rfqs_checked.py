import pygetwindow as gw
import pyautogui as gui
import clipboard
import re

# Setings
browser = "Firefox Developer Edition"

def get_page_text():
    gui.hotkey("ctrl", "a")   # Send Ctrl+A to select all text in the window
    gui.hotkey("ctrl", "c")   # Send Ctrl+C to copy the selected text to the clipboard
    return clipboard.paste()  # Retrieve the copied text from the clipboard

def mark__all_rfqs_checked(page_text):
    # Regex pattern: "RFQ" followed by 7 digits
    pattern = r"RFQ\d{7}"

    # Find all matching substrings using the regex pattern
    rfq_matches = re.findall(pattern, page_text)

    # Write the current checked IDs back to checked.txt
    with open('checked.txt', 'w') as checked_file:
        checked_file.write('\n'.join(rfq_matches))

def main():

    browser_window = gw.getWindowsWithTitle(browser)[0] # Get the browser window by its title
    browser_window.activate()   # Activate the brwoser window
    page_text = get_page_text() # Retrieve page text
    mark__all_rfqs_checked(page_text)


if __name__ == "__main__":
    main()