import pandas as pd
import os.path

import matplotlib.pyplot as plt
print("reading table")
# Read the CSV file
df = pd.read_csv(os.path.join(os.path.dirname(__file__), 'adc_data.csv'))
df["tv"]=df["Voltage"] * 8.09e-3 + 1.14
df["ti"]=df["Current"] * 5.40e-3 + 0.799

filtered_data = df[(df['Index'] >= 1700) & (df['Index'] <= 6000)]


average_current = filtered_data['ti'].mean()

print(f"Average current from index 1700 to 6000: {average_current:.2f}")
print(f"Number of data points in range: {len(filtered_data)}")


# Plot Voltage and Current vs Index
# Plot Voltage vs Index
plt.figure(figsize=(8, 5))
plt.plot(df['Index'], df['tv'], marker='o', color='blue', label='Voltage')
plt.xlabel('Index')
plt.ylabel('Voltage')
plt.title('Voltage vs Index')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Plot Current vs Index
plt.figure(figsize=(8, 5))
plt.plot(df['Index'], df['ti'], marker='o', color='red', label='Current')
plt.xlabel('Index')
plt.ylabel('Current')
plt.title('Current vs Index')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()