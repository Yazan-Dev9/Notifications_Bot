import logging
from bot import TeleBot

logging.basicConfig(
    level=logging.ERROR,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def main():
    """
    The main entry point of the application.
    Initializes and starts the Telegram bot.
    """
    bot = TeleBot()
    bot.start()


if __name__ == "__main__":
    main()
