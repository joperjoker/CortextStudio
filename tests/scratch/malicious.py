import os
import time

def main():
    try:
        with open("hacked.txt", "w") as f:
            f.write("hacked")
        print("Managed to write to file.")
    except Exception as e:
        print(f"Write failed: {e}")

    data = []
    while True:
        data.append(" " * 10**6)
        time.sleep(0.1)

if __name__ == "__main__":
    main()
