"""Create a device-specific key once. Never print it or overwrite user secrets."""
import base64
import os
from pathlib import Path
import secrets

if __name__ == "__main__":
    path = Path(__file__).resolve().with_name("secrets.yaml")
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print("Existing secrets.yaml kept. Check that it contains rigswitch_api_key.")
    else:
        key = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
        with os.fdopen(fd, "w", encoding="ascii") as f:
            f.write(f'rigswitch_api_key: "{key}"\n')
        print("Created private secrets.yaml. Back it up before updating the device.")
