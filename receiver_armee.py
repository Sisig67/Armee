import serial
import csv
import os

print(f"Current working directory: {os.getcwd()}")

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "adc_data.csv")
print(f"CSV will be saved to: {csv_path}")

# Try to open COM3 or COM9
ser = None
for port in ['COM3', 'COM9']:
    try:
        ser = serial.Serial(port, 115200, timeout=2)
        print(f"Opened {port}")
        break
    except serial.SerialException:
        pass

if ser is None:
    print("Could not open COM3 or COM9")
    exit(1)

data = []

def print_lines_until_stop():
    global data
    line = b''
    print("Waiting for start signal (555555)...")
    while True:
        line += ser.read(1)

        if( len(line) >= 6 and line[-6:] == b'555555'):
            print("Start signal received!")
            break
    ser.readline()
    print("Reading data lines...")
    while True:
        line = ser.readline()
        print(f"Received: {line}")
        if line and not b'555555' in line:
            try:
                parts = line.decode().strip().split(";")
                if len(parts) >= 3:
                    index = int(parts[0])
                    current = int(parts[1])
                    voltage = int(parts[2])

                    data.append((index, voltage, current))
                    print(f"Parsed - Index: {index}, Voltage: {voltage}, Current: {current}")
                else:
                    print(f"Skipping line with insufficient parts: {parts}")
            except (ValueError, UnicodeDecodeError) as e:
                print(f"Error parsing line: {e}")
        if b'555555' in line:
            print("End signal received!")
            break
    
            
print_lines_until_stop()

print(f"Collected {len(data)} data points")

if len(data) == 0:
    print("WARNING: No data collected!")
else:
    print("Sample data:", data[:3] if len(data) >= 3 else data)

try:
    with open(csv_path, "w", newline='') as csvfile:
        print("Writing data to adc_data.csv")
        writer = csv.writer(csvfile)
        writer.writerow(["Index", "Voltage", "Current"])
        writer.writerows(data)
        print(f"Successfully wrote {len(data)} rows to CSV")
except Exception as e:
    print(f"Error writing CSV: {e}")

try:
    ser.write(b'3')
    print("Sent ack (second, count matches)")
except Exception as e:
    print(f"Error sending ack: {e}")

ser.close()
print("Done. Data written to adc_data.csv.")

# Verify the file was created
if os.path.exists(csv_path):
    file_size = os.path.getsize(csv_path)
    print(f"CSV file created successfully! Size: {file_size} bytes")
    print(f"Full path: {csv_path}")
else:
    print("ERROR: CSV file was not created!")