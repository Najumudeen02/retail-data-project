
import json
import time

import requests

from config import API_URL, API_TIMEOUT, MAX_RETRIES
from logger import logger

#API_URL = "https://jsonplaceholder.typicode.com/posts/"

def extract_posts_from_file():

    try:
        with open("source_posts.json", "r", encoding="utf-8") as file:
            posts = json.load(file)

        logger.info("Source file extraction successful")
        return posts

    except (OSError, json.JSONDecodeError):
        logger.exception("Source file extraction failed")
        return None


def extract_posts():

    for attempt in range(1,MAX_RETRIES+1):
        try:
            
            response = requests.get(
                API_URL,
                timeout=API_TIMEOUT
            )

            if response.status_code == 200:
                logger.info("Request successful on attempt No: %s", attempt)
                posts = response.json()
                if isinstance(posts, list):
                    return posts
                else:
                    logger.error("Invalid API response")
                    if attempt < MAX_RETRIES:
                        time.sleep(2)
                 
            else:
                logger.error(
                "Request failed with status code: %s",
                    response.status_code
                    )
                logger.error(
                       "Request failed on attempt No: %s",
                       attempt
                    )

                if attempt < MAX_RETRIES:
                    time.sleep(2)

        except requests.exceptions.JSONDecodeError:
            logger.error("API returned invalid JSON")
            if attempt < MAX_RETRIES:
               time.sleep(2)

        except requests.exceptions.RequestException:
            logger.exception("Request failed on attempt No: %s ", attempt)
            if attempt < MAX_RETRIES:
                time.sleep(2)

    logger.error("All request attempts failed")
    return None