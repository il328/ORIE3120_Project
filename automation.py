import numpy as np
import pandas as pd
import pyarrow.parquet as pq

#change format into csv: edit- change the data title into (green/yellow/fhv/fhvhv)
#issue: there are no data for taxi in december



#trips = pq.read_table(f'2024/HV FHV/fhvhv_tripdata_2024-01.parquet')
#trips = trips.to_pandas()
#for month in range(2,13):
#    trips = pd.concat([trips, pq.read_table(f'2024/HV FHV/fhvhv_tripdata_2024-{month:02d}.parquet').to_pandas()], ignore_index=True)
#trips.to_csv(f'2024_fhvhv.csv', index=False)

trips = pq.read_table('2025/Green/green_tripdata_2025-01.parquet')
trips = trips.to_pandas()
for month in range(2,12):
    trips = pd.concat([trips, pq.read_table(f'2025/Green/green_tripdata_2025-{month:02d}.parquet').to_pandas()], ignore_index=True)
trips.to_csv(f'2025_green.csv', index=False)
