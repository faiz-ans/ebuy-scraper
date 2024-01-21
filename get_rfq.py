import pygetwindow as gw
import pyautogui as gui
import clipboard
import re
import time
from bs4 import BeautifulSoup as soup
#import openai

#openai.api_key = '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'
#openai.organization = "org-BgbYqUiJY2Bg1cc0ynIsK6qI"

def show_full_description():
    try: 
        link_loc = gui.locateOnScreen('images/show_more.png')   # Locate "show more" link
        gui.click(                                              # If found, click its center
            link_loc[0] + link_loc[2] // 2,
            link_loc[1] + link_loc[3] // 2
        )
        time.sleep(5)                                           # Wait for content to load
    
    except gui.ImageNotFoundException: return                   # If "show more" link not found, return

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

def get_line_items():
    # Regex pattern to find "Line Items" and the text between it and "Shipping Addresses"
    pattern = r"Line Items - \d+(.*?)(Shipping Addresses|$)"

    gui.hotkey('ctrl', 'a')                                     # Send Ctrl+A to select all text
    gui.hotkey('ctrl', 'c')                                     # Send Ctrl+C to copy the selected text
    page_text = clipboard.paste()                               # Retrieve the copied text
    match_line_items = re.search(pattern, page_text, re.DOTALL) # Search for the pattern

    # If a Line Items section was found
    if match_line_items:
        line_items_text = match_line_items.group(1).strip()     # Look for text within Line Items section
        
        # If there is text
        if line_items_text:
            elem = get_element('rfq-display-line-items-list')
        else:
            clipboard.copy('Line Items -')  # Copy the search string to the clipboard
            gui.hotkey('ctrl', 'f')
            time.sleep(5)
            gui.hotkey('ctrl', 'v')
            time.sleep(5)
            gui.press('esc') 
            gui.press('tab')
            gui.press('enter')
            time.sleep(5)

def get_description():
    elem = get_element('rfq-info-header-description')
    html = soup(elem, 'html.parser')        # Parse the retrieved HTML from the clipboard
    return html.get_text(strip=True)        # Return the text content of the paragraph

def get_attachments():
    return

def write_output():
    return

def main():
    browser = "Firefox Developer Edition"
    browser_window = gw.getWindowsWithTitle(browser)[0]     # Get the browser window by its title
    browser_window.activate()                               # Activate the brwoser window

    show_full_description()                                 # Show full description text
    line_items = get_line_items()                           # Get Line Items table
    description = get_description()                         # Get Description text
    attachments = get_attachments()                         # Get Attachments list
    write_output(description, attachments, line_items)      # Generate output

if __name__ == "__main__":
    main()