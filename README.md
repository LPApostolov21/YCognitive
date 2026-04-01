# ⚓ Burgas Chatbot

AI-powered local guide for Burgas, Bulgaria.
Built with Flask + Claude API. Bilingual: Bulgarian & English.

## Quick Start (Windows)

```powershell
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your .env file
copy .env.example .env
notepad .env   # paste your ANTHROPIC_API_KEY

# 5. Run
python app.py
```

Then open: http://127.0.0.1:5000

## Project Structure

```
BurgasBot/
├── app.py              # Flask routes
├── bot.py              # Claude API integration
├── config.py           # Settings from .env
├── city_data.yaml      # City knowledge + UI strings
├── bus_data.yaml       # BurgasBus lines & routes
├── requirements.txt
├── .env                # Your secrets (never share this!)
└── templates/
    └── index.html      # Bilingual chat UI
```

## Get your API key
https://console.anthropic.com → API Keys
