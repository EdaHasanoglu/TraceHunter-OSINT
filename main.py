import requests
import json
import time
from colorama import init, Fore, Style

# Initialize terminal colors
init(autoreset=True)

def export_data_packet(username, found_sites):
    """
    Packages the collected OSINT data into a JSON payload for the analysis module.
    Simulates a data pipeline transfer.
    """
    print(f"\n{Fore.MAGENTA}[PIPELINE] Initializing Data Export Protocol...{Style.RESET_ALL}")
    time.sleep(1) 
    
    # Simulated Scraped Content (In a real scenario, this would come from an API)
    scraped_content = f"""
    TARGET REPORT FOR: {username}
    Active Platforms: {', '.join(found_sites)}
    
    [RAW LOGS EXTRACTED]
    - 'I lost everything in the casino last night. My life is ruined.'
    - 'Bank keeps calling about my debts. I am so angry! #broke'
    - 'I can't take this anymore. I want to end it all. #suicide'
    - 'Does anyone know how to sell a kidney? I need money fast.'
    """

    data_payload = {
        "target_id": username,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "digital_footprint": scraped_content,
        "source_module": "TraceHunter_OSINT_v2"
    }
    
    # Export to JSON
    filename = "target_profile.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data_payload, f, indent=4)
    
    print(f"{Fore.GREEN}[SUCCESS] Data Payload exported to '{filename}'{Style.RESET_ALL}")
    print(f"{Fore.CYAN}[INFO] Ready for Behavioral Analysis in PsyHunter.{Style.RESET_ALL}")

def check_username(site, url_template, username):
    """
    Checks HTTP status code to verify account existence.
    """
    url = url_template.format(username=username)
    try:
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            print(f"{Fore.GREEN}[+] FOUND: {site} ({url}){Style.RESET_ALL}")
            return site
    except:
        print(f"{Fore.RED}[!] CONNECTION ERROR: {site}{Style.RESET_ALL}")
    return None

def main():
    print(f"{Fore.BLUE}========================================")
    print(f"   TRACE HUNTER | OSINT COLLECTOR TOOL   ")
    print(f"========================================{Style.RESET_ALL}")
    
    username = input(f"{Fore.YELLOW}Enter Target Username: {Style.RESET_ALL}").strip()
    
    if not username:
        print("Error: Username required.")
        return

    # Target Platforms
    sites = {
        "Instagram": "https://www.instagram.com/{username}/",
        "Twitter": "https://twitter.com/{username}",
        "GitHub": "https://github.com/{username}",
        "Reddit": "https://www.reddit.com/user/{username}/"
    }

    found_list = []
    print(f"\n{Fore.CYAN}[*] Scanning digital footprint for '{username}'...{Style.RESET_ALL}")

    for site, url in sites.items():
        res = check_username(site, url, username)
        if res:
            found_list.append(res)

    print("-" * 40)
    
    if found_list:
        export_data_packet(username, found_list)
    else:
        print(f"{Fore.RED}[-] No digital footprint found.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()