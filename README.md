# API-ABUSE SHIELD
### Intent-Aware API Abuse Detection System
**Architect: VSMK**

---

## 🛡️ Project Overview

API-ABUSE SHIELD is not just a rate limiter. It is an intelligent security system designed to detect **Logic Abuse** and **Behavioral Anomalies**. While traditional WAFs look for SQL Injection or XSS, this system looks for *intent*.

It answers the question: *"Is this user trying to buy a product, or are they scraping our entire database?"*

### 🚀 Key Features

1.  **Behavior Profiling:** Tracks metrics like Read/Write ratio, Request Intervals, and Endpoint Entropy per token.
2.  **Intent Explanation Engine:** Converts raw logs into human-readable sentences (e.g., "User is likely scraping data").
3.  **Logic Abuse Detection:** Identifies patterns like "Inventory Hoarding" (adding to cart without buying) or "pagination looping".
4.  **Real-Time Dashboard:** Visualizes high-risk tokens and active alerts.

---

## 🏗️ Architecture

The system is built on a modular Python architecture using **FastAPI** for high performance.

-   **`collector/`**: Middleware intercepts traffic and normalizes paths (e.g., converting `/products/123` to `/products/{id}`).
-   **`analyzer/`**:
    -   `behavior_profile.py`: Updates statistical profiles for every token.
    -   `sequence_analyzer.py`: Looks for repetitive loops in API calls.
    -   `anomaly_detector.py`: Applies heuristic rules to flag malicious intent.
-   **`explainer/`**: Generates natural language explanations for the dashboard.
-   **`storage/`**: SQLite database using SQLAlchemy ORM.
-   **`simulations/`**: Python scripts that generate realistic attack traffic to test the system.

---

## 🛠️ How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Shield (Server)
This will initialize the database and start the API on port 8000.
```bash
python -m api.main
```
*You should see the VSMK Banner in the terminal.*

### 3. Open the Dashboard
Visit [http://localhost:8000/dashboard](http://localhost:8000/dashboard) in your browser.
Initially, it will be empty.

### 4. Launch Attacks (Simulations)
Open a new terminal window to run the attack scripts.

**Scenario A: The Scraper**
Simulates a bot trying to download all product data.
```bash
python simulations/scraper_attack.py
```
*Watch the Dashboard update with a "HIGH RISK" alert and "DATA EXTRACTION" intent.*

**Scenario B: The Logic Abuser**
Simulates a user hoarding inventory.
```bash
python simulations/token_abuse.py
```

---

## 🧠 What I Learned
Building this project highlighted the difference between **Volume** and **Intent**.
-   **Volume** is easy to hide (just slow down).
-   **Intent** is hard to hide because the attacker *must* perform certain sequences to achieve their goal (e.g., visiting every page).
-   The **Normalizer** was critical; without it, `/products/1` and `/products/2` look like different behaviors. Normalizing them to `/products/{id}` reveals the pattern.

---
**Signed: VSMK**
