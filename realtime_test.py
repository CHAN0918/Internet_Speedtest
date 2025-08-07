import speedtest
import time
import os

def speed_test():
    test = speedtest.Speedtest()

    print("Running download test...")
    downspeed = test.download()
    downspeed = round(downspeed / (10**6), 2)

    print("Running upload test...")
    upspeed = test.upload()
    upspeed = round(upspeed / (10**6), 2)

    ping = test.results.ping

    return downspeed, upspeed, ping

def clear_screen():
    # For Windows use 'cls', for Mac/Linux use 'clear'
    os.system('cls' if os.name == 'nt' else 'clear')

# Run continuously
while True:
    clear_screen()
    print("=== Real-Time Internet Speed Monitor ===")
    try:
        down, up, ping = speed_test()
        print(f"Download Speed: {down} Mbps")
        print(f"Upload Speed:   {up} Mbps")
        print(f"Ping:           {ping} ms")
    except Exception as e:
        print("Error:", e)

    print("\nUpdating in 60 seconds...\n")
    time.sleep(60)
