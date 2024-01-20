import pygetwindow as gw
import pyautogui
import clipboard
import time
from bs4 import BeautifulSoup

def main():

    # Find the Firefox window by its title or other properties
    firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

    # Activate the Firefox window
    firefox_window.activate()

    # Copy the search string to the clipboard
    clipboard.copy("rfq-info-header-description")

    # Send Ctrl+Shift+C to open Inspector
    pyautogui.hotkey("ctrl", "shift", "c")
    time.sleep(5)

    # Send Ctrl+F to focus search bar
    pyautogui.hotkey("ctrl", "f")

    # Send Ctrl+A to select all text in search bar
    pyautogui.hotkey("ctrl", "a")

    # Send 'backspace' to delete any text in the search bar
    pyautogui.press("backspace")

    # Send Ctrl+V to paste the search string into the search bar
    pyautogui.hotkey("ctrl", "v")

    # Send 'enter' to commit search
    pyautogui.press("enter")
    time.sleep(5)

    # Ensure search was successful
    try:
        # If 'no matches' found
        pyautogui.locateOnScreen('images/no_matches.png')

        # Send Ctrl+Shift+I to close Inspector
        pyautogui.hotkey("ctrl", "shift", "i")

        # Return empty string
        return ""
    
    # Else if matches were found
    except pyautogui.ImageNotFoundException:

        # Send 'tab' thrice to focus HTML pane 
        pyautogui.press("tab", presses=3)

        # Send Ctrl+C to copy desired element
        pyautogui.hotkey("ctrl", "c")

        # Send Ctrl+Shift+I to close Inspector
        pyautogui.hotkey("ctrl", "shift", "i")

        # Parse the retrieved HTML from the clipboard
        soup = BeautifulSoup(clipboard.paste(), 'html.parser')

        # Extract the text content of the paragraph
        description_text = soup.get_text(strip=True)

        print(description_text)

        # Return text
        return description_text    

if __name__ == "__main__":
    main()