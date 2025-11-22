# 🔍 Header Security Analyzer

A lightweight Python tool that scans a website for missing security headers and predicts possible vulnerabilities.  
Professional, beginner-friendly, and designed for learning cybersecurity.

---

## 🚀 Features
- Detects missing headers:
  - `Content-Security-Policy`
  - `X-Frame-Options`
  - `Strict-Transport-Security`
  - `X-Content-Type-Options`
  - `Referrer-Policy`
  - `Permissions-Policy`
- Shows **“Possible Risk”** for missing headers
- CLI friendly with colored output and ASCII banner
- Easy to install and run
- Educational purposes only

---

## 📦 Installation

**Step 1 – Clone Repo**
```bash
https://github.com/AhsanAbbasi-cyber/Header-Analyzer.git
cd HeaderAnalyzer
**Step 2 – Create Virtual Environment**
python3 -m venv venv
** Step 3 – Activate Virtual Environment**
** For Linux/MAcOS:
source venv/bin/activate
** For Windows:
venv\Scripts\activate
** Step 4 - Install Dependencies**
pip install -r requirements.txt
** Step 5 - Run**
python3 scanner.py
->Enter a website URL when prompted, e.g., https://example.com
->Tool will scan headers and show Present / Missing + Possible Risk in colored output
** step 6 -Deactivate Virtual Environment**
 deactivate
