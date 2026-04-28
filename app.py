"""
Password Generator
==================
A secure Flask web app for generating strong random passwords.
Users select length and character types; passwords are generated server-side
using Python's `secrets` module (cryptographically secure).
Author: Python Developer Intern
"""

from flask import Flask, render_template, request, jsonify
import secrets
import string

app = Flask(__name__)


# ── Password Generator Logic ─────────────────────────────────────────────────

def generate_password(length: int, use_upper: bool, use_lower: bool,
                      use_digits: bool, use_symbols: bool) -> dict:
    """
    Generate a cryptographically secure random password.

    Args:
        length      : Desired password length (8–64)
        use_upper   : Include uppercase letters (A-Z)
        use_lower   : Include lowercase letters (a-z)
        use_digits  : Include digits (0-9)
        use_symbols : Include special symbols (!@#$%^&*)

    Returns:
        dict with 'password' and 'strength' keys, or 'error' on failure.
    """

    # Validate length
    if not (8 <= length <= 64):
        return {"error": "Password length must be between 8 and 64."}

    # Build character pool
    char_pool = ""
    guaranteed = []  # At least one char from each selected type

    if use_upper:
        char_pool += string.ascii_uppercase
        guaranteed.append(secrets.choice(string.ascii_uppercase))

    if use_lower:
        char_pool += string.ascii_lowercase
        guaranteed.append(secrets.choice(string.ascii_lowercase))

    if use_digits:
        char_pool += string.digits
        guaranteed.append(secrets.choice(string.digits))

    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        char_pool += symbols
        guaranteed.append(secrets.choice(symbols))

    if not char_pool:
        return {"error": "Please select at least one character type."}

    # Fill remaining slots
    remaining = length - len(guaranteed)
    password_chars = guaranteed + [secrets.choice(char_pool) for _ in range(remaining)]

    # Shuffle to avoid predictable positions (guaranteed chars always first otherwise)
    secrets.SystemRandom().shuffle(password_chars)

    password = "".join(password_chars)

    # Calculate strength
    active = sum([use_upper, use_lower, use_digits, use_symbols])
    if   length >= 16 and active == 4: strength = "Very Strong"
    elif length >= 12 and active >= 3: strength = "Strong"
    elif length >= 10 and active >= 2: strength = "Moderate"
    else:                               strength = "Weak"

    return {"password": password, "strength": strength}


# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Home page with password generator UI."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    """API endpoint — generate a password and return JSON."""
    data = request.get_json(silent=True) or {}

    length      = int(data.get("length", 16))
    use_upper   = bool(data.get("use_upper", True))
    use_lower   = bool(data.get("use_lower", True))
    use_digits  = bool(data.get("use_digits", True))
    use_symbols = bool(data.get("use_symbols", True))

    result = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    return jsonify(result)


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
