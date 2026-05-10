# CS 335 — Introduction to Artificial Intelligence
# API Assignment Starter Code — Northeastern Illinois University

import json
import requests

# Chosen API: Cat Facts API
BASE_URL = "https://catfact.ninja"

HEADERS = {
    "Content-Type": "application/json",
}


def divider(label):
    print(f"\n{'=' * 50}\n{label}\n{'=' * 50}")


# ── Call 1: GET request ───────────────────────────────────
def call_one_get():
    divider("CALL 1 — Random Cat Fact")

    url = f"{BASE_URL}/fact"

    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"[ERROR] {response.status_code}: {response.text}")


# ── Call 2: GET request ───────────────────────────────────
def call_two_post():
    divider("CALL 2 — Another Cat Fact")

    url = f"{BASE_URL}/fact"

    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"[ERROR] {response.status_code}: {response.text}")


# ── Call 3: Parameterized GET ─────────────────────────────
def call_three_parameterized(limit_num: int):
    divider(f"CALL 3 — Multiple Cat Facts | limit: {limit_num}")

    url = f"{BASE_URL}/facts"
    params = {"limit": limit_num}

    response = requests.get(url, headers=HEADERS, params=params)

    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"[ERROR] {response.status_code}: {response.text}")


if __name__ == "__main__":
    call_one_get()
    call_two_post()
    call_three_parameterized(3)