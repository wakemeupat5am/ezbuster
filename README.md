# EZ Directory Buster

A simple and fast directory brute-forcing tool for web servers.

## ⚙️ Features

- Multithreaded scanning (ThreadPoolExecutor)
- Custom wordlist support
- Adjustable intensity (number of threads)
- Colored output:
  - 🟢 200 / 301 / 302 — Found
  - 🟡 403 — Forbidden (exists but restricted)
  - 🔴 404 — Not found

---

## 🚀 Installation

```bash
git clone https://github.com/wakemeupat5am/ezbuster.git
cd ezbuster
pip install requirements.txt
```

---

## 📌 Usage

```bash
python3 main.py -t http://example.com -w wordlist.txt -i 20
```

### Arguments:

| Argument | Description |
|--------|--------|
| `-t`, `--target` | Target URL (e.g. http://site.com) |
| `-w`, `--wordlist` | Path to wordlist file |
| `-i`, `--intensity` | Number of threads (default: 10) |

---

## 📂 Example Wordlist

```txt
admin
login
dashboard
uploads
api
```

---

## 🧠 How It Works

1. Loads directories from the wordlist
2. Constructs URLs:
   ```
   http://target.com/<word>
   ```
3. Sends HTTP GET requests
4. Prints results based on status codes

---

## ⚠️ Limitations

- No support for:
  - Recursive scanning
  - Response size filtering
  - WAF bypass techniques
- May produce false positives (e.g., custom 404 pages)

---

## 📈 Possible Improvements

- Add:
  - Response length filtering
  - HEAD requests (for speed)
  - Randomized User-Agent
  - Proxy support
  - Logging to file
  - Rate limiting

---

## ⚖️ Disclaimer

Use this tool only on systems you are authorized to test. Unauthorized scanning may be illegal.

---

## 👨‍💻 Author

Gabiden Sagintay
