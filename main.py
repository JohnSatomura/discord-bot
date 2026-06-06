import discord
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

client = discord.Client(intents=intents)

# チャンネルごとの削除時間（秒）
CHANNEL_DELETE_TIME = {
    1511702293765029889: 5,      # 5秒で消える
    1511702816618709042: 5,      # 5秒で消える
    1511702389089107979: 10,     # 10秒で消える
    1511702726868734042: 10,     # 10秒で消える
}

# メッセージを保存するチャンネルID
SAVE_CHANNEL_ID = 1511703468606492802

async def save_message(message):
    try:
        save_channel = client.get_channel(SAVE_CHANNEL_ID)
        if save_channel:
            embed = discord.Embed(
                title=f"保存されたメッセージ",
                description=message.content or "（コンテンツなし）",
                color=discord.Color.blue()
            )
            embed.add_field(name="投稿者", value=message.author.mention, inline=False)
            embed.add_field(name="元チャンネル", value=message.channel.mention, inline=False)
            embed.add_field(name="投稿時刻", value=message.created_at.strftime("%Y-%m-%d %H:%M:%S"), inline=False)

            if message.attachments:
                embed.set_image(url=message.attachments[0].url)

            await save_channel.send(embed=embed)
    except Exception as e:
        print(f"メッセージ保存エラー: {e}")

async def delete_message_after_delay(message, delete_time):
    await asyncio.sleep(delete_time)
    try:
        await message.delete()
    except Exception as e:
        print(f"メッセージ削除エラー: {e}")

@client.event
async def on_ready():
    print(f'Botが起動しました: {client.user}')

@client.event
async def on_message(message):
    if message.channel.id in CHANNEL_DELETE_TIME:
        await save_message(message)
        delete_time = CHANNEL_DELETE_TIME[message.channel.id]
        asyncio.create_task(delete_message_after_delay(message, delete_time))

TOKEN = os.getenv('DISCORD_TOKEN')
if not TOKEN:
    raise ValueError("DISCORD_TOKEN environment variable is not set")
client.run(TOKEN)
