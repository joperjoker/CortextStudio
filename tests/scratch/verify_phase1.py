import urllib.request
import sys
import time

def verify():
    url = "http://localhost:16686"
    for _ in range(10):
        try:
            with urllib.request.urlopen(url) as response:
                if response.status == 200:
                    print("Jaeger User Interface is running and responsive.")
                    sys.exit(0)
        except Exception:
            pass
        time.sleep(2)
    print("Failed to reach Jaeger.")
    sys.exit(1)

if __name__ == "__main__":
    verify()
