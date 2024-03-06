import subprocess


def main():
    # Get RFQ data
    data = subprocess.run(['python', 'get_rfq.py'], capture_output=True, text=True)

    with open("rfq.txt", "w") as rfq_file:
        rfq_file.write(data.stdout)

if __name__ == "__main__":
    main()