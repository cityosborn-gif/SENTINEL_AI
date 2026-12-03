
# SENTINEL AI

**A Defensive Cybersecurity Analysis Platform**

SENTINEL AI is a Django-based cybersecurity learning and analysis platform designed to help users understand basic security checks and review potential security indicators.

## Features

- Password Strength Estimator
- SHA-256 and SHA-512 File Hash Calculator
- HTTP Security Header Analyzer
- Defensive Log Analyzer
- Security Activity History
- AI Assistant interface (integration pending)
- Security Reports guidance

## Technology Stack

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite

## Project Structure

```text
SENTINEL_AI/
├── config/
├── core/
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd SENTINEL_AI
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Apply migrations

```powershell
.\.venv\Scripts\python.exe manage.py migrate
```

### 5. Start the development server

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Security and Privacy

- Use made-up sample passwords only.
- Password checking runs in the browser.
- File hashing runs in the browser.
- Log files are processed in memory and are not saved.
- Activity history stores analysis summaries, not uploaded log contents.
- Never upload passwords, API keys, or confidential information.

## Authorized Use

SENTINEL AI is intended for defensive security education and authorized security analysis.

Only analyze systems and data you own or have explicit permission to assess.

## Project Status

Development in progress.

Automated tests currently cover the header analyzer, log analyzer, and activity recording.

## License

No license has been specified yet.
