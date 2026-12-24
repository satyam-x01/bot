# TeleDrive feedback bot

## Setup

1. Create a bot with [@BotFather](https://t.me/BotFather) and copy its token.
2. Copy `.env.example` to `.env` and put your BotFather token in `.env`:

```env
TELEGRAM_BOT_TOKEN=YOUR_BOT_TOKEN
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the bot:

PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN"
python bot.py
```

Linux/macOS:

```bash
export TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN"
python bot.py
```

When a user presses `/start`, the bot shows 1, 2, 3, 3.5, 4, 4.5 and 5 star buttons, plus a Developer button linking to `@s2u_007`.

## Railway deployment

1. Push this `bot` folder to GitHub.
2. In Railway, create a new project from the GitHub repository.
3. Set the service Root Directory to `/bot`.
4. Add a Railway variable named `TELEGRAM_BOT_TOKEN` with your BotFather token.
5. Deploy. Railway will use the included `Dockerfile`.
