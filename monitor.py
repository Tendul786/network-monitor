import os
import time

def ping(ip):
    # Windows: -n 1, Linux/Mac: -c 1
    cmd = f"ping -n 1 {ip} > nul"
    return os.system(cmd) == 0

def monitor():
    with open("devices.txt") as f:
        devices = f.read().splitlines()

    while True:
        with open("logs.txt", "a") as log:
            for ip in devices:
                status = "UP" if ping(ip) else "DOWN"
                log_entry = f"{time.ctime()} | {ip} | {status}\n"
                log.write(log_entry)
                print(log_entry.strip())
        time.sleep(5)

if __name__ == "__main__":
    print("Starting Network Monitor...")
    monitor()
