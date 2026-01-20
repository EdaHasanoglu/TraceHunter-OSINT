import requests
from colorama import init, Fore, Style

# Colorama'yı başlat
init(autoreset=True)

# ASCII Art Logo
logo = """
 _____ _____ _____ _____    _____ _____ _____ _____ _____ _____
|     |     |     |     |  |     |     |     |     |     |     |
|  T  |  R  |  A  |  C  |  |  E  |     |  H  |  U  |  N  |  T  |
|_____|_____|_____|_____|  |_____|_____|_____|_____|_____|_____|

                TRACE HUNTER - OSINT USERNAME CHECKER
"""

def check_username(site_name, url_template, username):
    """Belirtilen sitede username'i kontrol eder"""
    try:
        url = url_template.format(username=username)
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            print(f"{Fore.GREEN}[+] BULUNDU: {url}{Style.RESET_ALL}")
            return True
        elif response.status_code == 404:
            print(f"{Fore.RED}[-] BULUNAMADI: {site_name}{Style.RESET_ALL}")
            return False
        else:
            print(f"{Fore.YELLOW}[?] BEKLENMEDİK DURUM: {site_name} (Status: {response.status_code}){Style.RESET_ALL}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}[!] HATA: {site_name} kontrol edilemedi - {str(e)}{Style.RESET_ALL}")
        return False
    except Exception as e:
        print(f"{Fore.RED}[!] GENEL HATA: {site_name} - {str(e)}{Style.RESET_ALL}")
        return False

def main():
    # Logo'yu göster
    print(Fore.CYAN + logo + Style.RESET_ALL)
    print(Fore.YELLOW + "=" * 80 + Style.RESET_ALL)
    print(Fore.CYAN + "TRACE HUNTER - OSINT Username Checker" + Style.RESET_ALL)
    print(Fore.YELLOW + "=" * 80 + Style.RESET_ALL)

    # Kullanıcıdan username al
    username = input(Fore.WHITE + "Enter username to search: " + Style.RESET_ALL).strip()

    if not username:
        print(Fore.RED + "Error: Username cannot be empty!" + Style.RESET_ALL)
        return

    print(f"\n{Fore.CYAN}Starting scan...{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Target: {username}{Style.RESET_ALL}")
    print(Fore.YELLOW + "-" * 50 + Style.RESET_ALL)

    # Kontrol edilecek siteler
    sites = {
        "Instagram": "https://www.instagram.com/{username}/",
        "Twitter": "https://twitter.com/{username}",
        "GitHub": "https://github.com/{username}",
        "Reddit": "https://www.reddit.com/user/{username}/",
        "Twitch": "https://www.twitch.tv/{username}",
        "Spotify": "https://open.spotify.com/user/{username}",
        "Pinterest": "https://www.pinterest.com/{username}/",
        "SoundCloud": "https://soundcloud.com/{username}"
    }

    found_count = 0
    total_count = len(sites)

    # Her siteyi kontrol et
    for site_name, url_template in sites.items():
        if check_username(site_name, url_template, username):
            found_count += 1

    print(Fore.YELLOW + "-" * 50 + Style.RESET_ALL)
    print(f"{Fore.GREEN}Scan completed!{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Total sites: {total_count}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}Found profiles: {found_count}{Style.RESET_ALL}")
    print(f"{Fore.RED}Not found profiles: {total_count - found_count}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()