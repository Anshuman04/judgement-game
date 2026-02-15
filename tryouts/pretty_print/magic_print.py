import time

for i in range(5, 0, -1):
        print(f"\033[2K\rStarting game in {i}...", end="", flush=True)
        time.sleep(1)