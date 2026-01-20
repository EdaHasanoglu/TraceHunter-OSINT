# 👣 TraceHunter: Social Media OSINT Tool

**TraceHunter** is a Python-based Open Source Intelligence (OSINT) tool designed to track down usernames across popular social media platforms.

## 🎯 Project Objective
In the reconnaissance phase of cybersecurity, gathering information about a target's digital footprint is crucial. TraceHunter automates this process by checking the existence of a specific username on multiple platforms simultaneously.

## 🚀 How It Works
The tool utilizes the **HTTP Status Code** logic:
1.  Constructs a URL for each platform (e.g., `instagram.com/username`).
2.  Sends a GET request.
3.  Analyzes the response:
    - **Status 200 (OK):** Account exists ✅
    - **Status 404 (Not Found):** Account does not exist ❌

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** `requests` (for HTTP requests), `colorama` (for CLI aesthetics)
- **Error Handling:** Implements try-except blocks to manage connection timeouts and errors gracefully.

## 💻 Usage
```bash
# Install dependencies
pip install requests

# Run the tool
python main.py