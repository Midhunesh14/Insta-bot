# Instagram Downloader Telegram Bot

A Telegram bot that downloads Instagram Reels and Posts using `yt-dlp` and sends the video directly to users.

## Features

* Download Instagram Reels
* Download Instagram Posts
* Fast video delivery through Telegram
* Simple deployment on Railway, Render, VPS, or Docker
* Uses environment variables for secure token management

## Requirements

* Python 3.10+
* Telegram Bot Token
* Internet connection

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/instagram-telegram-bot.git
cd instagram-telegram-bot
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Bot Token

Set your Telegram bot token as an environment variable.

Linux/macOS:

```bash
export BOT_TOKEN="YOUR_BOT_TOKEN"
```

Windows:

```cmd
set BOT_TOKEN=YOUR_BOT_TOKEN
```

### Run the Bot

```bash
python bot.py
```

## Project Structure

```text
instagram-telegram-bot/
│
├── bot.py
├── requirements.txt
├── Procfile
├── README.md
```

## Railway Deployment

1. Push the project to GitHub.
2. Create a Railway account.
3. Create a new project from your GitHub repository.
4. Add the environment variable:

```text
BOT_TOKEN=YOUR_BOT_TOKEN
```

5. Deploy the project.

## requirements.txt

```text
python-telegram-bot==22.0
yt-dlp
```

## Procfile

```text
worker: python bot.py
```

## Usage

1. Start the bot using `/start`.
2. Send an Instagram Reel or Post URL.
3. Wait for the bot to download and upload the video.
4. Receive the video directly in Telegram.

## Disclaimer

This project is for educational purposes only. Users are responsible for complying with Instagram's Terms of Service and applicable copyright laws when downloading content.

## License

MIT License
