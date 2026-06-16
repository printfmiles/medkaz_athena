# MedKaz PDF Upload Test Client

Small Python client to test PDF upload to the MedKaz portal API.

## Setup

Install the `requests` library:

```bash
python -m pip install requests
```

## Run

```bash
python test_upload.py
```

You will be prompted for your username and password (password input is hidden).

## Expected success

On a successful upload:

- **Status code:** `200`
- **Response body:** may be `returnString` or similar confirmation from the server

## Files

| File | Purpose |
|------|---------|
| `metadata.json` | Visit/patient/provider metadata sent as the `description` form field |
| `test-files/sample.pdf` | PDF file uploaded as the `file` form field |
| `test_upload.py` | Upload script |
