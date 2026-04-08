import argparse
import requests
from concurrent.futures import ThreadPoolExecutor

parser = argparse.ArgumentParser(description="EZ directory buster")
parser.add_argument("-t", "--target", required=True, help="Target URL (e.g. http://site.com)")
parser.add_argument("-w", "--wordlist", required=True, help="Wordlist file")
parser.add_argument("-i", "--intensity", type=int, default=10)

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"   

args = parser.parse_args()

headers = {"User-Agent": "Mozilla/5.0"}


def load_wordlist(path):
    try:
        with open(path, "r") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("Wordlist not found")
        return []


def scan(word, base_url):
    full_url = base_url.rstrip("/") + "/" + word

    try:
        r = requests.get(full_url, headers=headers, timeout=3)

        if r.status_code in [200, 301, 302, 403]:
            print(f"{GREEN}[{r.status_code}] {full_url}{RESET}")
        elif r.status_code in [403]:
            print(f"{YELLOW}[{r.status_code}] {full_url}{RESET}")
        elif r.status_code in [404]:
            print(f"{RED}[{r.status_code}] {full_url}{RESET}")

    except requests.exceptions.RequestException:
        pass


if __name__ == "__main__":
    words = load_wordlist(args.wordlist)
    base_url = args.target

    with ThreadPoolExecutor(max_workers=args.intensity) as executor:
        executor.map(lambda word: scan(word, base_url), words)