import discord
from discord import app_commands
import requests

print("Bot file started")

TOKEN = "MTQ5MTI4OTk4NTg0NzAwMTE3OA.GCZv0m.6tx85mjBTtWvAwyWljFtWDtZa4M3oZiMyOMftM"

class MyClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

client = MyClient()

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.tree.command(name="rid", description="Get a Roblox user's ID from their username")
@app_commands.describe(username="Roblox username")
async def rid(interaction: discord.Interaction, username: str):
    await interaction.response.defer()

    try:
        # Get user ID
        url = "https://users.roblox.com/v1/usernames/users"
        payload = {
            "usernames": [username],
            "excludeBannedUsers": False
        }

        response = requests.post(url, json=payload, timeout=10)
        data = response.json()

        if not data.get("data"):
            await interaction.followup.send("User not found.")
            return

        user = data["data"][0]
        user_id = user["id"]

        # Get avatar
        avatar_url = f"https://thumbnails.roblox.com/v1/users/avatar-headshot?userIds={user_id}&size=150x150&format=Png&isCircular=false"
        avatar_data = requests.get(avatar_url).json()
        avatar_image = avatar_data["data"][0]["imageUrl"]

        # Send embed
        embed = discord.Embed(title=f"{user['name']}", color=0x00ff00)
        embed.add_field(name="User ID", value=user_id, inline=False)
        embed.add_field(name="Profile", value=f"https://www.roblox.com/users/{user_id}/profile", inline=False)
        embed.set_thumbnail(url=avatar_image)

        await interaction.followup.send(embed=embed)

    except Exception as e:
        await interaction.followup.send(f"Error: {e}")

client.run(TOKEN)