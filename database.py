
import mysql.connector
import os

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="healguard"
    )


if __name__ == "__main__":
    connection = get_connection()

    if connection.is_connected():
        print("MySQL connection successful!")

    connection.close()




    import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
       password=os.getenv("MYSQL_PASSWORD"),
        database="healguard"
    )


def insert_sensor_reading(patient_id, temperature, moisture):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO sensor_readings
        (patient_id, temperature, moisture)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (patient_id, temperature, moisture))
    connection.commit()

    print("Sensor reading inserted successfully!")

    cursor.close()
    connection.close()


if __name__ == "__main__":
    insert_sensor_reading(1, 36.4, 49.0)