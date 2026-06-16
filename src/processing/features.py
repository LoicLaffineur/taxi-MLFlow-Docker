import numpy as np
import pandas as pd

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Compute haversine distance in kilometers.
    """
    R = 6371  # Earth radius in km
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = np.sin(dlat/2)**2 + np.cos(lat1)*np.cos(lat2)*np.sin(dlon/2)**2
    return 2 * R * np.arcsin(np.sqrt(a))


def process_chunk(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply cleaning rules and feature engineering to a chunk.

    This function must be stateless: it only transforms the input chunk
    and returns the transformed version.

    Parameters
    ----------
    df : pd.DataFrame
        Raw chunk.

    Returns
    -------
    pd.DataFrame
        Processed chunk.
    """

    # --- Missing value handling ---
    df.dropna(inplace=True)

    # --- Cleaning rules ---
    # Remove negative or zero fares & fares above 60 USD
    df = df[(df["fare_amount"] > 0) & (df["fare_amount"] < 60)]

    # Remove impossible passenger counts (less than 1 or more than 6)
    df = df[(df["passenger_count"] >= 1) & (df["passenger_count"] <= 6)]

    # Remove invalid coordinates (NYC bounding box) - NY City approx. coordinates : 40.730610, -73.935242.
    df = df[
        (df["pickup_latitude"].between(40.5, 41)) &
        (df["pickup_longitude"].between(-74.3, -73.5)) &
        (df["dropoff_latitude"].between(40.5, 41)) &
        (df["dropoff_longitude"].between(-74.3, -73.5))
    ]

    # --- Feature engineering ---
    # Haversine distance
    df["distance_km"] = haversine_distance(
        df["pickup_latitude"],
        df["pickup_longitude"],
        df["dropoff_latitude"],
        df["dropoff_longitude"]
    )

    # Remove unrealistic distances (negative or above 100 km)
    df = df[(df["distance_km"] > 0) & (df["distance_km"] < 100)]

    # Datetime features
    df["hour"] = df["pickup_datetime"].dt.hour
    df["weekday"] = df["pickup_datetime"].dt.weekday
    df["month"] = df["pickup_datetime"].dt.month

    # Drop columns not needed for training
    cols_to_drop = ["pickup_datetime","key"]
    df = df.drop(columns=cols_to_drop, errors="ignore")

    return df
