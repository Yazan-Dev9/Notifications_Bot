import logging
from bs4 import BeautifulSoup

logger = logging.getLogger("ScraperLogger")


class Scraper:
    """
    Parses HTML content to extract user,
    shows, notifications, and messages.
    """
    def __init__(self, html_content) -> None:
        """
        Initializes the Scraper with HTML content and parses it using BeautifulSoup.

        :param html_content: The raw HTML content to be parsed.
        """
        self.soup = BeautifulSoup(html_content, 'html.parser')
        title_tag = self.soup.find('title')
        self.title: str | None = title_tag.text if title_tag else None
        logger.debug(f"Page Title: {self.title if self.title else 'N/A'}")

    def get_user(self) -> str | None:
        """Extracts the username from the HTML content."""
        user_tag = self.soup.find('a', class_="black-anchor")
        return str(user_tag.text) if user_tag else None

    def get_number_shows(self):
        """
        Extracts and counts the number of shows for each service from the HTML content.

        :return: A dictionary where keys are service names and values are show counts.
        """
        result = {}
        service = self.soup.select("div.info > a")
        shows = self.soup.select("div.info-icons > span:nth-child(3)")
        for i in range(len(service)):
            service_name = service[i].get_text(strip=True)
            show_count = shows[i].get_text(strip=True)
            result[service_name] = show_count
        logger.debug(f"Number of Shows Found: {len(result)}")
        return result

    def get_notifications(self) -> list[str]:
        """Extracts notifications from the HTML content."""
        notifications = []
        for span in self.soup.find_all('span', class_='desc'):
            notifications.append(span.get_text(strip=True))
        logger.debug(f"Extracted {len(notifications)} notifications.")
        return notifications

    def get_messages(self):
        """
        Extracts messages from the HTML content.

        :return: A list of extracted message strings.
        """
        messages = []
        for div in self.soup.find_all('div', class_='message'):
            messages.append(div.get_text())
        return messages
