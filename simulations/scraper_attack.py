import requests
import time
import random
import sys

# VSMK Simulation: Scraper Attack
# Simulates a bot scraping product pages sequentially with high volume

BASE_URL = "http://localhost:8000"
TOKEN = "malicious_scraper_bot_v1"

def run_attack():
    print(f"[*] Starting Scraper Attack Simulation on {BASE_URL}")
    print(f"[*] Token: {TOKEN}")
    
    endpoints = [
        "/products/list?page={i}",
        "/products/{id}",
        "/products/{id}/reviews",
        "/categories/electronics"
    ]
    
    count = 0
    try:
        while True:
            # Simulate sequential page access (Scraping behavior)
            page_id = count % 100
            prod_id = random.randint(1000, 9999)
            
            target = endpoints[0].format(i=page_id) if count % 3 == 0 else endpoints[1].format(id=prod_id)
            
            # Send request to the simulation endpoint
            # The middleware will catch this and log it
            try:
                requests.post(
                    f"{BASE_URL}/simulate/request",
                    json={"token": TOKEN, "endpoint": target, "method": "GET"},
                    headers={"X-API-Token": TOKEN},
                    timeout=2
                )
                sys.stdout.write(f"\r[+] Sent Scraper Request #{count+1} -> {target}")
                sys.stdout.flush()
            except Exception as e:
                print(f"\n[!] Connection Error: {e}")
                break
                
            count += 1
            
            # Fast, unnatural speed for scraping
            time.sleep(random.uniform(0.05, 0.2)) 
            
            if count >= 50:
                print("\n[*] Attack batch complete.")
                break
                
    except KeyboardInterrupt:
        print("\n[*] Attack Stopped.")

if __name__ == "__main__":
    run_attack()
