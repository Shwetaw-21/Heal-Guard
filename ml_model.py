

import joblib
import pandas as pd
from pathlib import Path
from database import get_connection

# Load newly trained Isolation Forest model
MODEL_PATH = Path(
    r"F:\Users\ADMIN\Heal Guard\isolation_forest_v2.pkl"
)

model = joblib.load(MODEL_PATH)

print("Loaded model: isolation_forest_v2.pkl")


def analyze_latest_reading():

    connection = get_connection()

    try:
        query = """
            SELECT reading_id, patient_id, temperature, moisture
            FROM sensor_readings
            ORDER BY reading_id DESC
            LIMIT 1
        """

        cursor = connection.cursor(dictionary=True)
        cursor.execute(query)
        reading = cursor.fetchone()

        if reading is None:
            print("No sensor readings found.")
            return

        reading_id = reading["reading_id"]
        temperature = float(reading["temperature"])
        moisture = float(reading["moisture"])

        features = pd.DataFrame({
            "temperature": [temperature],
            "moisture": [moisture]
        })

        prediction = model.predict(features)[0]
        anomaly_score = float(
            model.decision_function(features)[0]
        )

        status = "Normal" if prediction == 1 else "Anomaly"

        print("\nHEALGUARD ML ANALYSIS")
        print("-------------------------")
        print("Reading ID:", reading_id)
        print("Temperature:", temperature)
        print("Moisture:", moisture)
        print("Prediction:", status)
        print("Anomaly Score:", round(anomaly_score, 4))

        insert_query = """
            INSERT INTO ml_results
            (reading_id, anomaly_score, anomaly_status)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            insert_query,
            (reading_id, anomaly_score, status)
        )

        connection.commit()

        print("ML result saved successfully!")

    except Exception as error:
        connection.rollback()
        print("ML analysis error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    analyze_latest_reading()
