
from getpass import getpass
from pathlib import Path
from secrets import token_hex
from werkzeug.security import generate_password_hash

pin = getpass("Choose your secret 4-digit PIN: ")

if len(pin) != 4 or not pin.isdigit():
    raise SystemExit("PIN must contain exactly four digits.")

env_file = Path(".env")
secret_key = token_hex(32)
pin_hash = generate_password_hash(pin)

env_file.write_text(
    f"SECRET_KEY={secret_key}\n"
    f"BIRTHDAY_PIN_HASH={pin_hash}\n",
    encoding="utf-8"
)

print("Your PIN has been saved securely in .env!")
