import dotenv
import os
import logging

logger = logging.getLogger("ConfigLogger")


class ConfigData:
    """
    Manages configuration data loaded from a .env file.
    """
    def __init__(self, path) -> None:
        """
        Initializes ConfigData by loading environment variables from the specified path.

        :param path: The path to the .env file.
        """
        self.path: str = path
        self.isload: bool = dotenv.load_dotenv(self.path)

        if self.isload:
            logger.debug(f"Load config data from {self.path}")
        else:
            logger.warning(f"Failed in loading config data from {self.path} ***This maby get error***")

    def get_token(self) -> str:
        """
        Retrieves the Telegram bot token from environment variables.

        :return: The bot token as a string.
        """
        return str(os.getenv("BOT_TOKEN"))

    def get_api_id(self) -> str:
        """
        Retrieves the Telegram API ID from environment variables.

        :return: The API ID as a string.
        """
        return str(os.getenv("API_ID"))

    def get_api_hash(self) -> str:
        """
        Retrieves the Telegram API hash from environment variables.

        :return: The API hash as a string.
        """
        return str(os.getenv("API_HASH"))

    def get_url(self) -> str:
        """
        Retrieves the URL from environment variables.

        :return: The URL as a string."""
        return str(os.getenv("URL"))


config_data = ConfigData("./.env")
