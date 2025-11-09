import os
import logging
import json
from scraper import Scraper
from session import Cookies

logger = logging.getLogger("DataLogger")


class DataManager:
    """Manages the overall data extraction process."""
    def __init__(self, url, file_name="cookies.json") -> None:
        """
        Initializes the DataManager.

        :param url: The URL to scrape data from.
        :param file_name: The name of the file where cookies are stored.
        """
        self.url: str = url
        self.file_name: str = file_name
        self.cookies_manager: Cookies = Cookies()
        if not os.path.exists(file_name):
            logger.warning("Cookies file not found.")
            self.cookies_manager.get_and_save_cookies(self.url, file_name)

    async def get_username(self) -> str:
        """Fetches and returns the username from the specified URL."""
        self.loaded_cookies = self.cookies_manager.load_cookies(self.file_name)

        if self.loaded_cookies:
            response = self.cookies_manager.use_cookies(self.url, self.loaded_cookies)

            if response:
                logger.debug("Successfully received response!")
                logger.debug(f"Response status: {response.status_code}")

                data = Scraper(response.text)
                username: str = str(data.get_user())
                logger.info(f"Username: {username}")
                return username
            else:
                logger.error("Error in making the HTTP request.")
        else:
            logger.error("Error in loading cookies.")
        return "N/A"

    async def get_notifications(self) -> list[str] | None:
        """Fetches and returns notifications from the specified URL."""
        self.loaded_cookies = self.cookies_manager.load_cookies(self.file_name)

        if self.loaded_cookies:
            response = self.cookies_manager.use_cookies(self.url, self.loaded_cookies)

            if response:
                logger.debug("Successfully received response!")
                logger.debug(f"Response status: {response.status_code}")

                data = Scraper(response.text)
                notifications = data.get_notifications()
                logger.info(f"Notifications: {notifications}")
                return notifications
            else:
                logger.error("Error in making the HTTP request.")
        else:
            logger.error("Error in loading cookies.")
        return None

    async def get_last_notification(self) -> str | None:
        """Return the last notification (first in list)."""
        notifications = await self.get_notifications()
        if notifications:
            return notifications[0]
        return None

    def handler_json(self, file_name, data=None, method="r"):
        """
        Handles reading from or writing to a JSON file.

        :param file_name: The name of the JSON file.
        :param data: Data to write (if method is 'w').
        :param method: Operation mode ('r' for read, 'w' for write).
        :return: Loaded JSON data if reading, or boolean success status if writing.
        """
        if method == "r":
            try:
                with open(file_name, method, encoding="utf-8") as file:
                    return json.load(file)
            except Exception as e:
                logger.error(e)
        elif method == "w":
            try:
                with open(file_name, method, encoding="utf-8") as file:
                    json.dump(data, file, indent=2, ensure_ascii=False)
                return True
            except Exception as e:
                logger.error(e)
                return False

    async def update_notification(self, file_name) -> bool:
        """
        Fetches current notifications and writes them to the specified JSON file.

        :param file_name: The name of the JSON file to write to.
        :return: True if the file was created/updated successfully, False otherwise.
        """
        notifications = await self.get_notifications()
        self.handler_json(file_name, notifications, "w")
        if os.path.exists(file_name):
            logger.debug(f"Create {file_name} successfully!")
            return True
        else:
            logger.error(f"Failed to create {file_name}")
            return False

    async def check_new_notifications(self, file_name="data.json") -> bool:
        """
        Checks if there are new notifications compared to the stored data.
        If new notifications are found, it updates the stored data.

        :param file_name: The name of the JSON file storing old notifications.
        :return: True if new notifications were found and updated, False otherwise.
        """
        notifications = await self.get_notifications()
        old_notifications = self.handler_json(file_name, method="r")
        if notifications != old_notifications:
            if await self.update_notification(file_name):
                logger.debug("Fetched new notifications")
                return True
            else:
                return False
        else:
            logger.debug("No new notifications")
            return False
