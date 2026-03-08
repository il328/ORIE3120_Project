import pandas as pd
import pyarrow.parquet as pq
import glob

print("script started", flush=True)

# yellow = pd.read_parquet("2024/yellow/yellow_tripdata_2024-01.parquet")
# green = pd.read_parquet("2024/green/green_tripdata_2024-01.parquet")
# hv = pd.read_parquet("2024/hv/fhvhv_tripdata_2024-01.parquet")

# print(yellow.columns)
# print(green.columns)
# print(hv.columns)

def load_year_type(year, taxi_type):
    files = glob.glob(f"{year}/{taxi_type}/*.parquet")
    print(f"Loading {taxi_type} {year}: {len(files)} files", flush=True)

    dfs = []
    for file in files:
        print(f"  reading {file}", flush=True)
        df = pd.read_parquet(file)
        df["year"] = year
        dfs.append(df)

    combined = pd.concat(dfs, ignore_index=True)
    print(f"{taxi_type} {year} shape: {combined.shape}", flush=True)
    return combined

# yellow
yellow_2024 = load_year_type(2024, "yellow")
yellow_2025 = load_year_type(2025, "yellow")

yellow = pd.concat([yellow_2024, yellow_2025], ignore_index=True)
yellow["taxi_type"] = "yellow"

yellow = yellow.rename(columns={
    "tpep_pickup_datetime": "pickup_datetime",
    "tpep_dropoff_datetime": "dropoff_datetime"
})

yellow.to_parquet("yellow_2024_2025.parquet", index=False)
print("Saved yellow_2024_2025.parquet", flush=True)