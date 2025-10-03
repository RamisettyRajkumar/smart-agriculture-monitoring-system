# scripts/simulate_iot.py - generate a sample CSV of sensor readings
import csv, time, random
from datetime import datetime, timedelta

def generate(path='data/sensor_sample.csv', rows=100):
    start = datetime.now() - timedelta(hours=rows)
    with open(path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['timestamp','temperature_c','humidity_pct','soil_moisture_pct'])
        for i in range(rows):
            ts = (start + timedelta(hours=i)).isoformat()
            writer.writerow([ts, round(20+random.uniform(-5,5),2), round(50+random.uniform(-20,20),2), round(30+random.uniform(-15,15),2)])
    print('Generated', path)

if __name__ == '__main__':
    generate()
