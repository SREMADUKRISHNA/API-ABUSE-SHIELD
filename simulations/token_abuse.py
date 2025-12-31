import requests
import time
import random
import sys

# VSMK Simulation: Logic Abuse (Inventory Hoarding)
# Simulates adding items to cart repeatedly without checking out

BASE_URL = "http://localhost:8000"
TOKEN = "logic_abuser_user_x"

def run_abuse():
    print(f"[*] Starting Logic Abuse Simulation on {BASE_URL}")
    print(f"[*] Token: {TOKEN}")
    
    # Pattern: Add to cart repeatedly (Resource Exhaustion logic)
    actions = [
        ("POST", "/cart/add"),
        ("POST", "/cart/add"),
        ("GET", "/cart/status"),
        ("POST", "/cart/add")
    ]
    
    count = 0
    try:
        while True:
            action = actions[count % len(actions)]
            method, endpoint = action
            
            try:
                requests.post(
                    f"{BASE_URL}/simulate/request",
                    json={"token": TOKEN, "endpoint": endpoint, "method": method},
                    headers={"X-API-Token": TOKEN},
                    timeout=2
                )
                sys.stdout.write(f"\r[+] Sent Abuse Request #{count+1} -> {method} {endpoint}")
                sys.stdout.flush()
            except Exception as e:
                print(f"\n[!] Connection Error: {e}")
                break
            
            count += 1
            time.sleep(0.5) # Slower than scraper, but logic is wrong
            
            if count >= 20:
                print("\n[*] Abuse batch complete.")
                break

    except KeyboardInterrupt:
        print("\n[*] Abuse Stopped.")

if __name__ == "__main__":
    run_abuse()
