# Student Helper Discord Bot

## Project Description

The Student Helper Discord Bot is a Python-based bot designed to help college students with studying, homework advice, and educational resources.

The bot also allows students to ask questions and receive Google search results with useful website links.

## Features

- `/help` - Shows information about the bot.
- `/study` - Provides study tips.
- `/homework` - Provides homework advice.
- `/resources` - Shares CMCC and programming learning resources.
- `/ask` - Searches Google and returns useful search results.
- Automatic Google search replies to messages in the `student-help` channel.

## Technologies Used

- Python 3
- discord.py
- requests
- asyncio
- os
- Serper API (Google Search)

## Requirements

Before installing the bot, you need:

- Python 3 installed.
- A Discord account.
- A Discord application and bot created in the Discord Developer Portal.
- A Serper API key.
  
## Installation Instructions

1. Clone or download this GitHub repository.
2. Open Terminal in the project folder.
3. Create a virtual environment:

   `python3 -m venv venv`

4. Activate the virtual environment:

   `source venv/bin/activate`

5. Install the required packages:

   `pip install -r requirements.txt`

## Discord Bot Setup

1. Visit https://discord.com/developers/applications/.
2. Create a Discord application.
3. Open the Bot section and create the bot.
4. Enable Message Content Intent.
5. Invite the bot to your Discord server using OAuth2 URL Generator.
6. Give the bot these permissions:
   - View Channels
   - Send Messages
   - Read Message History
   - Use Application Commands

## Environment Variables

The bot uses environment variables to protect private keys.

Set your Discord token:

`export DISCORD_TOKEN="your_discord_bot_token"`

Set your Serper API key:

`export SERPER_API_KEY="your_serper_api_key"`

Never upload actual tokens or API keys to GitHub.

## Running the Bot

After installing the requirements and setting the environment variables, run:

`python3 bot.py`

Keep the program running while testing the bot.

## Production Deployment

For production the bot should run on an online hosting service that supports continuous Python processes.

Deployment steps:

1. Choose a hosting service that supports always-on background workers.
2. Connect the GitHub repository.
3. Set the start command to `python3 bot.py`.
4. Install dependencies using `pip install -r requirements.txt`.
5. Add `DISCORD_TOKEN` and `SERPER_API_KEY` as private environment variables in the hosting service.
6. Start the application and check its logs.
7. Test the bot commands in Discord.

A hosting plan that supports continuous processes is required for 24/7 operation. Free plans may have usage limits or sleeping restrictions.

## Project Purpose

This project demonstrates how Python can be used to create a Discord bot that provides educational support and connects students with useful online learning resources.
