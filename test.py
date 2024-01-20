import pygetwindow as gw
import pyautogui
import clipboard
import re
import time
#import openai

#openai.api_key = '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'
#openai.organization = "org-BgbYqUiJY2Bg1cc0ynIsK6qI"

def expand_description():
    try: 
        # Locate "show more" link
        show_more_coords = pyautogui.locateOnScreen('images/show_more.png')

        # If found, click its center
        pyautogui.click(
            show_more_coords[0] + show_more_coords[2] // 2,
            show_more_coords[1] + show_more_coords[3] // 2
        )

        # Wait for content to load
        time.sleep(10)
    
    # If "show more" link not found, continue
    except pyautogui.ImageNotFoundException:
        pass 

def expand_line_items():
    # Copy the search string to the clipboard
    clipboard.copy("Line Items -")

    pyautogui.hotkey("ctrl", "f")
    time.sleep(2)

    pyautogui.hotkey("ctrl", "v")
    time.sleep(2)

    pyautogui.hotkey("esc")
    time.sleep(5)

    pyautogui.hotkey("tab")
    time.sleep(2)   

    pyautogui.hotkey("enter")
    time.sleep(5)  

def get_attachments_old(rfq_info):
    # Pattern to find "Attachments"
    pattern_attachments = r"Attachments\s*(.*?)(Line Items|$|Shipping Addresses)"

    # Search for the pattern in the input string
    match_attachments = re.search(pattern_attachments, rfq_info, re.DOTALL)

    if match_attachments:
        print("===Attachments===")
        attachments_text = match_attachments.group(1).strip()
        if attachments_text:
            attachments = [attachment.strip() for attachment in attachments_text.split('\n') if attachment.strip()]
            for attachment in attachments:
                print(attachment)
        else:
            print("Too Many Bruh")

def get_line_items(rfq_info):
    # Pattern to find "Line Items" and text between it and "Shipping Addresses"
    pattern_line_items = r"Line Items - \d+(.*?)(Shipping Addresses|$)"

    # Search for the pattern in the input string
    match_line_items = re.search(pattern_line_items, rfq_info, re.DOTALL)

    if match_line_items:
        print("\n===Line Items===")
        line_items_text = match_line_items.group(1).strip()
        if line_items_text:
            print(line_items_text)
        else:
            print("Too Many Bruh")

def get_parts():
    # Find the Firefox window by its title or other properties
    firefox_window = gw.getWindowsWithTitle("Firefox Developer Edition")[0]  # Replace with the actual window title

    # Activate the Firefox window
    firefox_window.activate()

    # Show full RFQ description text
    expand_description()

    # Send Ctrl+A to select all text in the window
    pyautogui.hotkey("ctrl", "a")

    # Send Ctrl+C to copy the selected text to the clipboard
    pyautogui.hotkey("ctrl", "c")

    # Retrieve the copied text from the clipboard
    page_text = clipboard.paste()

    # Remove everything before "RFQ Details"
    #rfq_info = re.sub(r'.*?RFQ Details\s+RFQ ID', 'RFQ Details\nRFQ ID', page_text, flags=re.DOTALL)

    # Remove everything after and including "Quote Details"
    #rfq_info = re.sub(r'Quote Details.*', '', rfq_info, flags=re.DOTALL)

    # // FOR DEV PURPOSES //
      
    # Get RFQ ID Number and write RFQ to file
    rfq_id = re.search(r'RFQ ID\s+(\w+)\s+RFQ Title', page_text, flags=re.DOTALL)
    with open(rfq_id.group(1) + '.txt', 'w') as file:
        file.write(page_text)

    # // END DEV CODE //


    # Get and print attachments
    #get_attachments(page_text)

    # Get and print line items
    get_line_items(page_text)


def too_many_line_items():
    with open('toomanylineitems.txt', 'r') as file:
        rfq_info = file.read()

    # Define the regular expression pattern to find "Line Items" and text between it and "Shipping Addresses"
    pattern = r"Line Items - \d+(.*?)(Shipping Addresses|$)"

    # Search for the pattern in the input string
    match_line_items = re.search(pattern, rfq_info, re.DOTALL)

    if match_line_items:
        print("\n===Line Items===")
        line_items_text = match_line_items.group(1).strip()
        if line_items_text:
            print(line_items_text)
        else:
            # Too many line items

            # Copy the search string to the clipboard
            clipboard.copy("Line Items")

            # Send Ctrl+F to open the Find dialog
            pyautogui.hotkey("ctrl", "f")

            # Wait for the Find dialog to appear (you may need to adjust the delay)
            time.sleep(2)

            # Send Ctrl+V to paste the search string into the Find input field
            pyautogui.hotkey("ctrl", "v")

            # Wait for a moment to allow Firefox to perform the search
            time.sleep(2)

            # Send Esc to close the Find dialog
            pyautogui.press("esc")

            # Send Enter to open the link of the found string (assuming it's a link)
            pyautogui.press("enter")

def main():
    get_parts()

if __name__ == "__main__":
    main()