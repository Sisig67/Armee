import pandas as pd
import os.path

import matplotlib.pyplot as plt
print("reading table")
# Read the CSV file
df = pd.read_csv(os.path.join(os.path.dirname(__file__), 'adc_data.csv'))
print("read")
# Filter data for the specified range (1500 to 6300)
filtered_data = df[(df['Index'] >= 1500) & (df['Index'] <= 4200)]

# Calculate average current for the filtered range
average_current = filtered_data['Current'].mean()

print(f"Average current from index 1500 to 6300: {average_current:.2f}")
print(f"Number of data points in range: {len(filtered_data)}")

