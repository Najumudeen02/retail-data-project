from extraction import extract_posts, extract_posts_from_file
from transformation import transform_posts, filter_incremental_posts
from validation import validate_posts,validate_source_posts
from database import (
    initialize_database,
    get_last_successful_run,
    initialize_pipeline_metadata,
    run_database_transaction,
    start_pipeline_run,
    finish_pipeline_run
    )
from logger import logger

def main():

    run_id = None
    try:

        initialize_database()
        initialize_pipeline_metadata()
        run_id = start_pipeline_run()
        last_run = get_last_successful_run()

        if last_run is None:
            logger.info("First pipeline run detected")
        else:
            logger.info(
                "Incremental pipeline run. Last successful run: %s",
                last_run
            )

        # Temporary: using local file as the source for incremental testing
        posts = extract_posts_from_file()
        

        if posts is None:
            logger.warning("Extraction failed. Pipeline stopped.")
            finish_pipeline_run(run_id, "FAILED", 0)
            return
        
        if not validate_source_posts(posts):
            logger.warning("Source validation failed. Pipeline stopped.")
            finish_pipeline_run(run_id, "FAILED", 0)
            return

        incremental_posts = filter_incremental_posts(posts, last_run)

        if not incremental_posts:
            logger.info("No incremental records found. Pipeline completed.")
            finish_pipeline_run(run_id, "SUCCESS", 0)
            return
        
        clean_posts = transform_posts(incremental_posts)

        if not clean_posts:
            logger.info("No records processed. Watermark not updated.")
            return
        
        if validate_posts(incremental_posts, clean_posts):
            run_database_transaction(clean_posts)
            finish_pipeline_run(
            run_id,
            "SUCCESS",
            len(clean_posts)
            )
            
        else:
            logger.error("Validation failed. Load stopped.")
            finish_pipeline_run(run_id, "FAILED", 0)

    except Exception:

        if run_id is not None:
            finish_pipeline_run(run_id, "FAILED", 0)
        logger.exception("Pipeline failed due to an unexpected error")
        raise

if __name__ == "__main__":
    main()