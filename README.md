# 🔐 SecurePass — Password Generator

A sleek, dark-themed Flask web application for generating **cryptographically secure** random passwords.  
Built with Python's `secrets` module — far safer than `random` for security-sensitive applications.

---

## ✨ Features

- 🔢 Adjustable length (8 to 64 characters) via a smooth slider
- 🔠 Toggle character types: Uppercase, Lowercase, Numbers, Symbols
- 💪 Real-time password strength indicator (Weak / Moderate / Strong / Very Strong)
- 📋 One-click **Copy to Clipboard** button
- 👁️ Show/Hide password toggle
- ⌨️ Press **Enter** to generate instantly
- 📜 In-session password history (last 5 passwords)
- 🌙 Beautiful dark theme with glassmorphism design
- 📱 Fully responsive mobile layout

---

## 🛠️ Tech Stack

| Layer    | Technology                     |
|----------|--------------------------------|
| Backend  | Python 3.x + Flask             |
| Crypto   | `secrets` module (built-in)    |
| Frontend | HTML5 + Bootstrap 5 + JS       |
| Fonts    | Inter + JetBrains Mono         |
| Deploy   | Render (gunicorn)              |

---

## 🔒 Security Note

This app uses Python's `secrets` module, which uses the OS's cryptographically secure random number generator (`os.urandom`).  
This is **significantly more secure** than Python's standard `random` module and is suitable for generating passwords, tokens, and keys.

---

## 🚀 Local Installation

```bash
# 1. Navigate to project
cd password_generator

# 2. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Install requirements
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser
# http://127.0.0.1:5000
```

---

## ☁️ Deploy to Render

```bash
# Push to GitHub
git init
git add .
git commit -m "SecurePass Password Generator"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/password_generator.git
git push -u origin main
```

**Render Settings:**
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app`

---

## 📁 Project Structure

```
password_generator/
├── app.py                  # Flask backend + password generation logic
├── requirements.txt
├── Procfile
├── README.md
├── templates/
│   └── index.html          # Full UI (dark theme, sliders, options)
├── static/
│   └── style.css           # Dark theme CSS
└── screenshots/
```

---

## 🔑 Password Strength Scale

| Strength     | Criteria                                     |
|--------------|----------------------------------------------|
| Very Strong  | 16+ chars with all 4 character types         |
| Strong       | 12+ chars with 3+ character types            |
| Moderate     | 10+ chars with 2+ character types            |
| Weak         | Short length or fewer character types        |

---

## 📸 Screenshots

> **Pages to capture:**
> - **Default State** — Page loaded with auto-generated password (Very Strong)
> - **Custom Settings** — Set length to 8, only lowercase selected (shows Weak)
> - **Copy Confirmed** — After clicking copy, shows "Copied!" message

![Password Generator](screenshots/generator.png)
![Strong Password](screenshots/strong_password.png)
![Mobile View](screenshots/mobile.png)

---

## 📝 License

MIT — Free for academic and personal use.
