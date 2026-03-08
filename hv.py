import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import glob
import gc
import os

files = sorted(glob.glob("2024/hv/*.parquet") + glob.glob("2025/hv/*.parquet"))

output_file = "hv_2024_2025.parquet"

if os.path.exists(output_file):
    os.remove(output_file)

writer = None

for file in files:

    print(f"Processing {file}", flush=True)

    df = pd.read_parquet(
        file,
        columns=[
            "pickup_datetime",
            "dropoff_datetime",
            "PULocationID",
            "DOLocationID",
            "trip_miles",
            "base_passenger_fare",
            "congestion_surcharge",
        ],
    )

    year = 2024 if "2024/" in file else 2025

    df["year"] = year
    df["taxi_type"] = "hvfhv"

    # set congestion fee
    if year == 2024:
        df["cbd_congestion_fee"] = 0.0
    else:
        try:
            extra = pd.read_parquet(file, columns=["cbd_congestion_fee"])
            df["cbd_congestion_fee"] = extra["cbd_congestion_fee"]
        except:
            df["cbd_congestion_fee"] = 0.0

    df = df.rename(columns={
        "trip_miles": "trip_distance",
        "base_passenger_fare": "fare_amount",
    })

    df = df[
        [
            "taxi_type",
            "year",
            "pickup_datetime",
            "dropoff_datetime",
            "PULocationID",
            "DOLocationID",
            "trip_distance",
            "fare_amount",
            "congestion_surcharge",
            "cbd_congestion_fee",
        ]
    ]

    table = pa.Table.from_pandas(df, preserve_index=False)

    if writer is None:
        writer = pq.ParquetWriter(output_file, table.schema)

    writer.write_table(table)

    del df
    del table
    gc.collect()

if writer is not None:
    writer.close()

print("Saved hv_2024_2025.parquet", flush=True)