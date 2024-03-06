import subprocess

def main():
    subprocess.Popen(['python', 'get_rfq.py'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    #stdout, stderr = process.communicate()
    #print(stdout)
    

if __name__ == "__main__":
    main()      
    print("executing further code")             