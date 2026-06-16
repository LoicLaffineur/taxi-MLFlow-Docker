import pandas as pd
import logging

# Configure simple logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def read_in_chunks(path: str, chunksize: int, dtypes: dict, datetime_cols: list):
    """
    Generator that reads a large CSV file chunk by chunk.

    Parameters
    ----------
    path : str
        Path to the CSV file.
    chunksize : int
        Number of rows per chunk.
    dtypes : dict
        Dictionary of optimized dtypes for numeric columns.
    datetime_cols : list
        Columns to parse as datetime.

    Yields -- Return but doesn't stop the generator until all chunks are read
    ------
    pd.DataFrame
        A chunk of the dataset.
    """

    logging.info(f"Reading file: {path}")
    logging.info(f"Chunksize: {chunksize}")

    # Create an iterator that yields chunks
    chunk_iter = pd.read_csv(
        path,
        dtype=dtypes,
        parse_dates=datetime_cols,
        chunksize=chunksize,
        low_memory=False,
        on_bad_lines="warn"  # skip corrupted lines and log a warning
    )

    for i, chunk in enumerate(chunk_iter):
        logging.info(f"Chunk {i} loaded ({len(chunk)} rows)")

        # Basic corruption check: count missing values
        missing = chunk.isna().sum().sum()
        if missing > 0:
            logging.warning(f"Chunk {i}: {missing} missing values detected")

        yield chunk  # return chunk to the pipeline
