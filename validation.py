from datetime import datetime

from logger import logger


def validate_source_posts(posts):

    required_fields = {"user_id", "post_id", "title", "updated_at"}

    for post in posts:
        if not required_fields.issubset(post.keys()):
            missing_fields = required_fields - post.keys()
            logger.error("Source validation failed: Missing required fields: %s", missing_fields)
            return False

        if not isinstance(post["updated_at"],str) or not post["updated_at"].strip() :
            logger.error("Source validation failed: updated_at must be a non-empty string")
            return False

        if not isinstance(post["user_id"],int):
            logger.error("Source validation failed: user_id must be an integer")
            return False

        if not isinstance(post["post_id"],int):
            logger.error("Source validation failed: post_id must be an integer")
            return False

        if not isinstance(post["title"],str) or not post["title"].strip():
            logger.error("Source validation failed: title must be a non-empty string")
            return False
                
        try:
           datetime.fromisoformat(post["updated_at"])
        except ValueError:
            logger.error("Source validation failed:updated_at is not a valid timestamp")
            return False

    logger.info("Source validation passed")
    # if every record survived the loop
    return True

def validate_posts(posts, clean_posts):

    valid = True

    if len(posts) == len(clean_posts):
        logger.info("Validation passed: all records transformed")
    else:
        logger.error("Validation failed: transformation count mismatch")
        valid = False

    if any(post["post_id"] is None for post in clean_posts):
        logger.error("Validation failed: missing post ids")
        valid = False
    else:
        logger.info("Validation passed: no missing post ids")

    post_ids = [post["post_id"] for post in clean_posts]

    if len(post_ids) == len(set(post_ids)):
        logger.info("Validation passed: no duplicate post IDs")
    else:
        logger.error("Validation failed: duplicate post IDs found")
        valid = False

    if any(not post["title"] for post in clean_posts):
        logger.error("Validation failed: missing titles")
        valid = False
    else:
        logger.info("Validation passed: no missing titles")

    return valid