import pygetwindow as gw
import pyautogui
import clipboard
import re
import time
#import openai

#openai.api_key = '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'
#openai.organization = "org-BgbYqUiJY2Bg1cc0ynIsK6qI"

def get_line_items():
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

    # Remove everything before and including "Category(s)"
    rfq_info = re.sub(r'.*?Category\(s\)', '', page_text, flags=re.DOTALL)

    # Remove everything after and including "Quote Details"
    rfq_info = re.sub(r'Quote Details.*', '', rfq_info, flags=re.DOTALL)

    with open('page.txt', 'w') as file:
        file.write(rfq_info)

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
            print("Too Many Bruh")

def main():
    get_line_items()

if __name__ == "__main__":
    main()