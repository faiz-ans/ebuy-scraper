import pygetwindow as gw
import pyautogui
import time
import random
from datetime import datetime

def refresh_page():
    # Send Ctrl+R to refresh page
    pyautogui.hotkey('ctrl', 'r')
 
    # Wait for page refresh
    time.sleep(10)

def main():
    # Start Refreshing
    print("Refresher.py Start")

    while True:
        # Find the Firefox window by its title or other properties
        browser_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

        # Activate the Firefox window
        browser_window.activate()

        # Refresh page to keep log in session alive
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("Refreshed at:", timestamp)
        refresh_page()

        # Sleep for a 5 minutes and a random duration between 0 to 30 seconds
        random_delay = random.randint(0, 30)
        time.sleep(300 + random_delay)

if __name__ == "__main__":
    main()
    