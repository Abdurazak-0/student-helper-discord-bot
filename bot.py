
import discord
from discord.ext import commands
import os
import requests
import asyncio


# Set up the bot
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


# Search Google using Serper
def search_google(question):
    api_key = os.getenv("SERPER_API_KEY")

    if not api_key:
        return None

    url = "https://google.serper.dev/search"

    headers = {
        "X-API-KEY": api_key,
        "Content-Type": "application/json"
    }

    data = {
        "q": question,
        "gl": "us",
        "hl": "en",
        "num": 3
    }

    response = requests.post(
        url,
        headers=headers,
        json=data,
        timeout=30
    )

    response.raise_for_status()

    return response.json().get("organic", [])


# Get an answer from Google
async def get_answer(question):
    try:
        results = await asyncio.to_thread(
            search_google, question
        )

        if results is None:
            return "Google Search API key is missing."

        if not results:
            return "Sorry, I could not find any results."

        answer = "Here are some Google search results:\n\n"

        for result in results:
            title = result.get("title", "Search result")
            link = result.get("link", "")
            description = result.get(
                "snippet",
                "No description available."
            )

            answer += (
                f"**{title}**\n"
                f"{description}\n"
                f"{link}\n\n"
            )

        return answer[:1950]

    except requests.RequestException:
        return "Google Search is not available right now."

    except Exception as error:
        print("Search error:", error)
        return "Something went wrong. Please try again."


# Check when the bot starts
@bot.event
async def on_ready():
    print("Student Helper Bot is online!", flush=True)
    print("Bot name:", bot.user, flush=True)

    try:
        synced = await bot.tree.sync()
        print(
            f"Commands are ready! Total commands: {len(synced)}",
            flush=True
        )

    except Exception as error:
        print("Command sync error:", error, flush=True)


# Help command
@bot.tree.command(
    name="help",
    description="Show bot information"
)
async def help_command(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Hello! I am the Student Helper Bot.\n"
        "I can help with studying, homework, and school resources.\n"
        "Try /study, /homework, /resources, or /ask."
    )


# Study command
@bot.tree.command(
    name="study",
    description="Get a study tip"
)
async def study(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Study tip: Review your notes every day. "
        "Take short breaks when you study!"
    )


# Homework command
@bot.tree.command(
    name="homework",
    description="Get a homework tip"
)
async def homework(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Homework tip: Write down your assignments "
        "and their due dates. Start with one task at a time!"
    )


# Resources command
@bot.tree.command(
    name="resources",
    description="Find college and programming resources"
)
async def resources(interaction: discord.Interaction):
    await interaction.response.send_message(
        "**Student Learning Resources**\n\n"
        "**1. CMCC College**\n"
        "https://www.cmcc.edu/\n\n"
        "**2. Python Programming**\n"
        "https://docs.python.org/3/tutorial/\n\n"
        "**3. Java Programming**\n"
        "https://docs.oracle.com/en/java/\n\n"
        "**4. W3Schools**\n"
        "https://www.w3schools.com/\n\n"
        "**5. MDN Web Development**\n"
        "https://developer.mozilla.org/en-US/docs/Learn_web_development\n\n"
        "**6. GitHub Skills**\n"
        "https://skills.github.com/"
    )


# Ask command
@bot.tree.command(
    name="ask",
    description="Search Google for a question"
)
async def ask(
    interaction: discord.Interaction,
    question: str
):
    await interaction.response.defer()

    answer = await get_answer(question)

    await interaction.followup.send(answer)


# Reply 
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.guild is None:
        return

    if message.channel.name != "student-help":
        await bot.process_commands(message)
        return

    question = message.content.strip()

    if len(question) >= 3:
        answer = await get_answer(question)
        await message.reply(answer)

    await bot.process_commands(message)


# Start the bot
token = os.getenv("DISCORD_TOKEN")
search_key = os.getenv("SERPER_API_KEY")

if token and search_key:
    print("Starting Student Helper Bot...", flush=True)
    bot.run(token)
else:
    print("Please add your Discord token and Serper API key.", flush=True)
