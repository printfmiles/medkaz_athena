import os
from dotenv import load_dotenv

load_dotenv()

REQUIRED_KEYS = [
    "ATHENA_CLIENT_ID",
    "ATHENA_CLIENT_SECRET",
    "ATHENA_AUTH_URL",
    "ATHENA_TOKEN_URL",
    "ATHENA_BASE_API_URL",
    "ATHENA_REDIRECT_URI",
    "ATHENA_TEST_PATIENT_ID",
    "MEDKAZ_UPLOAD_URL",
    "MEDKAZ_USERNAME",
    "MEDKAZ_PASSWORD",
]

OPTIONAL_KEYS = [
    "ATHENA_PRACTICE_ID",
    "ATHENA_DEPARTMENT_ID",
]

def mask_value(value: str) -> str:
    if not value:
        return "MISSING"
    if len(value) <= 6:
        return "***"
    return value[:3] + "***" + value[-3:]

def main():
    print("Athena / MedKaz Environment Check")
    print("=" * 40)

    missing = []

    print("\nRequired values:")
    for key in REQUIRED_KEYS:
        value = os.getenv(key)
        if not value:
            missing.append(key)
        print(f"- {key}: {mask_value(value)}")

    print("\nOptional values:")
    for key in OPTIONAL_KEYS:
        value = os.getenv(key)
        print(f"- {key}: {mask_value(value)}")

    print("\nResult:")
    if missing:
        print("Missing required values:")
        for key in missing:
            print(f"- {key}")
        print("\nNext step: fill these values in a local .env file before running Athena OAuth tests.")
    else:
        print("All required values are present. Ready for OAuth discovery testing.")

if __name__ == "__main__":
    main()
