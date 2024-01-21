import pygetwindow as gw
import pyautogui as gui
import clipboard
import time
from bs4 import BeautifulSoup

def get_element(tag_id, tag_inst=1, openInspector=True, closeInspector=True):

    # If Inspector is not already open:
    if openInspector:
        gui.hotkey('ctrl', 'shift', 'c')    # Send Ctrl+Shift+C to open Inspector
        time.sleep(5)                       # Wait for Inspector to open
    clipboard.copy(tag_id)                  # Copy the search string to the clipboard
    gui.hotkey('ctrl', 'f')                 # Send Ctrl+F to focus search bar
    gui.hotkey('ctrl', "a")                 # Send Ctrl+A to select all text in search bar
    gui.press('backspace')                  # Send 'backspace' to delete any text in the search bar
    gui.hotkey('ctrl', 'v')                 # Send Ctrl+V to paste the search string into the search bar
    gui.press('enter', presses=tag_inst)    # Send 'enter' to commit search
    time.sleep(5)                           # Wait for search

    # Ensure search was successful
    try: 
        gui.locateOnScreen('images/no_matches.png') # If search fails:
        if closeInspector: 
            gui.hotkey('ctrl', 'shift', 'i') # If marked, send Ctrl+Shift+I to close Inspector
        return ""                            # Return empty string
    
    # If search successful:
    except gui.ImageNotFoundException:                  
        gui.press('tab', presses=3)          # Send 'tab' thrice to focus HTML pane
        gui.hotkey('ctrl', 'c')              # Send Ctrl+C to copy desired elemen
        if closeInspector: 
            gui.hotkey('ctrl', 'shift', 'i') # If marked, send Ctrl+Shift+I to close Inspector
        return clipboard.paste()             # Return retrieved HTML element

def main():

    # Find the Firefox window by its title or other properties
    firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

    # Activate the Firefox window
    firefox_window.activate()

    # Parse the retrieved HTML from the clipboard
    soup = BeautifulSoup(get_element("rfq-info-header-description"), 'html.parser')

    # Extract the text content of the paragraph
    description_text = soup.get_text(strip=True)

    print(description_text)

    # Return text
    return description_text    

if __name__ == "__main__":
    main()