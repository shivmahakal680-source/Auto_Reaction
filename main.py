from telethon import TelegramClient, events
import config
import asyncio

api_id = config.API_ID
api_hash = config.API_HASH
bot_token = config.BOT_TOKEN
target_chats = config.TARGET_CHAT_IDS
reaction_emoji = config.REACTION_EMOJI
reaction_delay = config.REACTION_DELAY

client = TelegramClient('bot_session', api_id, api_hash).start(bot_token=bot_token)

@client.on(events.NewMessage(chats=target_chats))
async def react_to_message(event):
    await asyncio.sleep(reaction_delay)
    await event.message.react(reaction_emoji)

print("Auto Reaction Bot is running...")
client.run_until_disconnected()