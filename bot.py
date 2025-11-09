import asyncio
import logging
from pyrogram import filters
from pyrogram.client import Client
from pyrogram.sync import idle
from data import DataManager
from config import config_data

logger = logging.getLogger("BotLogger")


class TeleBot:
    """A Telegram bot client to handle commands and send notifications."""

    def __init__(self) -> None:
        """
        Initializes the TeleBot with API credentials and sets up the Pyrogram client.
        """
        self.api_id: int = int(config_data.get_api_id())
        self.api_hash: str = config_data.get_api_hash()
        self.bot_token: str = config_data.get_token()
        self.chat_id: int | None = None
        self.data = DataManager(config_data.get_url(), "cookies.json")
        self.app = Client(
            "notification_bot",
            api_id=self.api_id,
            api_hash=self.api_hash,
            bot_token=self.bot_token,
        )
        self.register_handlers()

    def register_handlers(self) -> None:
        """Registers command handlers for the bot."""
        self.app.on_message(filters.command("start"))(self.start_command_handler)
        self.app.on_message(filters.command("help"))(self.help_command_handler)
        self.app.on_message(filters.command("user"))(self.user_command_handler)
        self.app.on_message(filters.command("notifications"))(self.notifications_command_handler)

    async def start_command_handler(self, client, message):
        """Handles the /start command, setting the chat ID."""
        self.chat_id = message.chat.id
        await message.reply(f"**Hi {message.chat.first_name}** \n Welcome to the Notification Bot!")

    async def help_command_handler(self, client, message):
        """Handles the /help command."""
        await message.reply("This bot helps you receive notifications about your work.")

    async def user_command_handler(self, client, message):
        """Handles the /user command, retrieving and displaying the username."""
        username = await self.data.get_username()
        await message.reply(f"Username: {username}")

    async def notifications_command_handler(self, client, message):
        """Handles the /notifications command, retrieving and displaying all notifications."""
        notifications = await self.data.get_notifications()
        text = ""
        if notifications:
            notifications_list = notifications
            for notification in notifications_list:
                text += notification + "\n##########\n"
        else:
            text = "Dont have any notifications"
        await message.reply(f"Notifications:\n{text}")

    async def send_notifications(self):
        """
        Periodically checks for new notifications and sends them to the registered chat ID.
        Runs indefinitely, sleeping for 1700 seconds between checks.
        """
        logger.debug("Starting notification checker...")
        while True:
            try:
                if await self.data.check_new_notifications():
                    last_notification = await self.data.get_last_notification()
                    if last_notification and self.chat_id is not None:
                        await self.app.send_message(
                            chat_id=self.chat_id,
                            text=f"New Notification: {last_notification}",
                        )
            except Exception as e:
                logger.error(f"Error while checking notifications: {e}")
            await asyncio.sleep(1700)

    def start(self):
        """Starts the bot, runs the notification checker task, and keeps the client idle."""
        with self.app:
            self.app.loop.create_task(self.send_notifications())
            idle()


def start():
    """Initializes and starts the Telegram bot."""
    bot = TeleBot()
    bot.start()


if __name__ == "__main__":
    start()
