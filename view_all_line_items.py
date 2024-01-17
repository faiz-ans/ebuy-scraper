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
    clipboard.copy("Line Items -")

    pyautogui.hotkey("ctrl", "f")
    time.sleep(5)

    pyautogui.hotkey("ctrl", "v")
    time.sleep(5)

    pyautogui.hotkey("esc")
    time.sleep(5)

    pyautogui.hotkey("tab")
    time.sleep(2)   

    pyautogui.hotkey("enter")
    time.sleep(5)      

if __name__ == "__main__":
    main()