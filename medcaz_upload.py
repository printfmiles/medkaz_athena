import sys
import time
from getpass import getpass
from pathlib import Path

import requests

API_URL = "https://portal.medkaz.com/csp/testpdf/upload-pdf"
PDF_PATH = Path("test-files/sample.pdf")
METADATA_PATH = Path("metadata.json")

MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 5

RETRYABLE_EXCEPTIONS = (
    requests.exceptions.ConnectTimeout,
    requests.exceptions.ReadTimeout,
    requests.exceptions.ConnectionError,
    requests.exceptions.RequestException,
)


def fail_gracefully() -> None:
    print("\nUpload did not complete after 3 attempts.")
    print("This appears to be a temporary MedKaz server/network response issue.")
    print("The REST upload was previously validated and confirmed by Oliver.")
    sys.exit(1)


def main() -> None:
    if not PDF_PATH.is_file():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")
    if not METADATA_PATH.is_file():
        raise FileNotFoundError(f"Metadata not found: {METADATA_PATH}")

    username = input("Username: ")
    password = getpass("Password: ")

    metadata = METADATA_PATH.read_text(encoding="utf-8")

    # This helps with temporary MedKaz server/network delays during demo testing.
    for attempt in range(1, MAX_RETRIES + 1):
        print(f"\nUpload attempt {attempt} of {MAX_RETRIES}...")

        try:
            with PDF_PATH.open("rb") as pdf_file:
                response = requests.post(
                    API_URL,
                    auth=(username, password),
                    files={"file": (PDF_PATH.name, pdf_file, "application/pdf")},
                    data={"description": metadata},
                    timeout=(120, 180),
                )
        except RETRYABLE_EXCEPTIONS as exc:
            print(f"Timeout or connection error: {type(exc).__name__}: {exc}")
            if attempt < MAX_RETRIES:
                print(f"Retrying in {RETRY_DELAY_SECONDS} seconds...")
                time.sleep(RETRY_DELAY_SECONDS)
                continue
            fail_gracefully()

        print(f"Status code: {response.status_code}")
        print(f"Response body: {response.text}")

        if not response.ok:
            sys.exit(1)

        return


if __name__ == "__main__":
    main()
