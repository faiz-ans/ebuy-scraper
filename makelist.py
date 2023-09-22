import pygetwindow as gw
import pyautogui
import clipboard
import re

# Find the Firefox window by its title or other properties
firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

# Activate the Firefox window
firefox_window.activate()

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

file_path = "checked.txt"

# Save the filtered text to a file, each on a new line, if not in the set of RFQs to omit
with open(file_path, "w", encoding="utf-8") as file:
    for rfq in rfq_matches:
        if rfq not in rfq_to_omit:
            file.write(rfq + '\n')

print(f"Filtered RFQs saved to {file_path}")