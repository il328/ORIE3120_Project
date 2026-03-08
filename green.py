#pushed or naur
import pandas as pd
import glob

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

# green
green_2024 = load_year_type(2024, "green")
green_2025 = load_year_type(2025, "green")

green = pd.concat([green_2024, green_2025], ignore_index=True)
green["taxi_type"] = "green"

green = green.rename(columns={
    "lpep_pickup_datetime": "pickup_datetime",
    "lpep_dropoff_datetime": "dropoff_datetime"
})

green.to_parquet("green_2024_2025.parquet", index=False)
print("Saved green_2024_2025.parquet", flush=True)