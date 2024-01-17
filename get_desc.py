import pygetwindow as gw
import pyautogui
import clipboard
import time

def main():

    # Find the Firefox window by its title or other properties
    firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

    # Activate the Firefox window
    firefox_window.activate()

    # Copy the search string to the clipboard
    clipboard.copy("rfq-info-header-description")

    pyautogui.hotkey("ctrl", "shift", "c")
    time.sleep(5)

    pyautogui.hotkey("ctrl", "f")
    time.sleep(2)

    pyautogui.hotkey("ctrl", "v")
    time.sleep(2)

    pyautogui.hotkey("enter")
    time.sleep(5)

    try:
        pyautogui.locateOnScreen('images/no_matches.png')

        pyautogui.hotkey("tab")
        pyautogui.hotkey("tab")
        pyautogui.hotkey("tab")
        time.sleep(2)

        pyautogui.hotkey("ctrl", "c")
        time.sleep(2)

        pyautogui.hotkey("ctrl", "shift", "i")
        time.sleep(2)

        # Retrieve the copied text from the clipboard
        return clipboard.paste()
    
    except pyautogui.ImageNotFoundException:
        pyautogui.hotkey("ctrl", "shift", "i")
        pass        

if __name__ == "__main__":
    main()