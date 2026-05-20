import pandas as pd
import numpy as np

np.random.seed(42)

rows = 50

distance_km = np.random.uniform(1, 20, rows).round(2)
traffic_level = np.random.randint(1, 11, rows)
prep_time = np.random.randint(10, 41, rows)

delivery_time = (
    5
    + (distance_km * 2.5)
    + (traffic_level * 3)
    + (prep_time * 0.8)
    + np.random.normal(0, 5, rows)
).round(2)

df = pd.DataFrame({
    'Distance_km': distance_km,
    'Traffic_Level': traffic_level,
    'Preparation_Time_min': prep_time,
    'Delivery_Time_min': delivery_time
})

df.to_csv('food_delivery_data.csv', index=False)

print("CSV file generated successfully!")
print(df.head())