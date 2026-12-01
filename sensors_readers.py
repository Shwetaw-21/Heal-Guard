from ml_model import analyze_latest_reading
import serial
import time
from database import insert_sensor_reading

# ESP32 settings
PORT = "COM7"
BAUD_RATE = 9600

# Provisional moisture calibration
DRY_VALUE = 3144
WET_VALUE = 2601

# Existing test patient ID
PATIENT_ID = 1


def convert_moisture(raw_value):
    percentage = (
        (DRY_VALUE - raw_value)
        / (DRY_VALUE - WET_VALUE)
    ) * 100

    return round(max(0, min(100, percentage)), 2)


esp32 = None

try:
    esp32 = serial.Serial(PORT, BAUD_RATE, timeout=5)
    time.sleep(2)

    print("================================")
    print("       HEALGUARD SYSTEM")
    print("================================")
    print("ESP32 connected!")
    print("MySQL database connected through database.py")
    print("Waiting for sensor readings...")

    while True:
        line = esp32.readline().decode(
            "utf-8", errors="ignore"
        ).strip()

        if not line.startswith("DATA,"):
            continue

        values = line.split(",")

        if len(values) != 4:
            continue

        raw_moisture = int(values[1])
        voltage = float(values[2])
        temperature = float(values[3])

        moisture = convert_moisture(raw_moisture)

        print("\nNew HealGuard Reading")
        print("--------------------------")
        print("Raw moisture:", raw_moisture)
        print("Moisture index:", moisture, "%")
        print("Temperature:", temperature, "C")
        print("Temperature voltage:", voltage, "V")

        # Save sensor readings to MySQL
        insert_sensor_reading(
            PATIENT_ID,
            temperature,
            moisture
        )
        print("\nRunning HealGuard AI Analysis...")
        analyze_latest_reading()

        
        print("Database: Reading saved successfully!")
        print("ML prediction: Pending sensor calibration")
        print("Next reading expected in approximately 1 minute.")

except serial.SerialException as error:
    print("ESP32 connection error:", error)

except KeyboardInterrupt:
    print("\nHealGuard monitoring stopped.")

except Exception as error:
    print("System error:", error)

finally:
    if esp32 is not None and esp32.is_open:
        esp32.close()
        print("ESP32 connection closed.")

