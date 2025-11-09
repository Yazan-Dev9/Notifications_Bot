import browser_cookie3
import json
import os
import logging
from requests import Session, Response
from requests.cookies import RequestsCookieJar
from requests.exceptions import RequestException
from urllib.parse import urlparse

logger = logging.getLogger("CookiesLogger")


class Cookies:
    """Manages browser cookies for HTTP requests."""
    def __init__(self) -> None:
        """
        Initializes the Cookies class with default empty attributes for cookie data.
        """
        self.name: str = ""
        self.value: str = ""
        self.domain: str = ""
        self.path: str = ""
        self.expires: int | None = None

    def get_and_save_cookies(self, url, filename="cookies.json") -> bool:
        """
        Fetches cookies from the Brave browser for the specified URL
        and saves them to a JSON file.

        :param url: The URL to extract the domain from for cookie fetching.
        :param filename: The name of the file to save the cookies to.
        :return: True if cookies were successfully saved, False otherwise.
        """
        self.domain = (urlparse(url).hostname) or urlparse(url).netloc
        try:
            cookies = browser_cookie3.brave(domain_name=self.domain)
            cookies_list = []
            for c in cookies:
                cookies_list.append(
                    {
                        "name": c.name,
                        "value": c.value,
                        "domain": c.domain,
                        "path": c.path,
                        "expires": c.expires,
                    }
                )
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(cookies_list, file, ensure_ascii=False, indent=2)

            if os.path.exists(filename):
                logger.info(f"Save Cookies at file name: {filename}")
                return True
            else:
                logger.warning(f"File {filename} dont exists")
                return False
        except Exception as e:
            logger.error(f"Error while fetching and saving cookies: {e}")
            return False

    def load_cookies(self, filename="cookies.json") -> RequestsCookieJar | None:
        """
        Loads cookies from a JSON file and returns a RequestsCookieJar.

        :param filename: The name of the JSON file to load cookies from.
        :return: A RequestsCookieJar object containing the loaded cookies, or None on failure.
        """
        try:
            with open(filename, "r", encoding="utf-8") as file:
                cookies_list = json.load(file)

            jar = RequestsCookieJar()
            for ck in cookies_list:
                self.name = ck.get("name")
                self.value = ck.get("value", "")
                self.domain = ck.get("domain")
                self.path = ck.get("path", "/")
                self.expires = ck.get("expires")
                if self.name is not None:
                    jar.set(
                        name=self.name,
                        value=self.value,
                        domain=self.domain,
                        path=self.path,
                        expires=self.expires,
                    )
            logger.debug(f"Loaded Cookies from file name: {filename}")
            return jar
        except FileNotFoundError:
            logger.error(f"File {filename} not found.")
            return None
        except Exception as e:
            logger.error(f"Error while loading cookies: {e}")
            return None

    def use_cookies(self, url, cookies_jar) -> Response | None:
        """
        Uses the provided cookiejar to make an HTTP GET request to the specified URL.

        :param url: The URL to make the GET request to.
        :param cookies_jar: The RequestsCookieJar containing the cookies to use.
        :return: The requests.Response object if successful, or None on failure.
        """
        try:
            session = Session()
            session.cookies.update(cookies_jar)
            response: Response = session.get(url)
            response.raise_for_status()
            logger.info("Response received successfully!")
            logger.debug(f"Response content: {response.text[:15]}")
            return response
        except RequestException as e:
            logger.error(f"Error in HTTP request: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return None
