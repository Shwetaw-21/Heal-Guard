# HealGuard 🩹
### Smart Wound Monitoring System Using Machine Learning

HealGuard is a smart wound monitoring prototype designed to monitor wound-related temperature and moisture readings and identify unusual patterns using machine learning. It combines sensor data, database storage, anomaly detection and a dashboard to help visualize wound monitoring data.

## 🎯 Project Overview

Monitoring chronic and diabetic wounds requires regular observation. HealGuard explores how sensor data and machine learning can be used to identify unusual changes in temperature and moisture readings.

The system collects sensor readings, stores them in MySQL, and applies an Isolation Forest model to identify potential anomalies.

## ✨ Features

- 🌡️ Temperature monitoring
- 💧 Moisture monitoring
- 🤖 Machine learning-based anomaly detection
- 📊 Interactive dashboard using Streamlit
- 🗄️ MySQL database integration
- 🚨 Anomaly identification using Isolation Forest

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Dashboard |
| MySQL | Database |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Plotly | Data visualization |
| ESP32 | Sensor data acquisition |
| LM35 | Temperature sensor |
| Capacitive Moisture Sensor | Moisture sensing |

## 🧠 Machine Learning

HealGuard uses the **Isolation Forest** algorithm, an unsupervised machine learning technique, to detect unusual patterns in sensor readings.

- **Input features:** Temperature and moisture
- **Algorithm:** Isolation Forest
- **Output:** Normal or Anomaly

The model is intended for experimental anomaly detection and is not a clinical diagnostic tool.

## 🏗️ System Workflow

1. Sensor readings are collected.
2. Temperature and moisture data are transferred to the application.
3. Readings are stored in MySQL.
4. The machine learning model analyzes the readings.
5. The dashboard displays readings and anomaly results.

## 📂 Project Components

- `dashboard.py` – Streamlit dashboard
- `database.py` – Database connection and operations
- `ml_model.py` – Machine learning functionality
- `sensor_reader.py` – Sensor data reading functionality
- `sensors_readers.py` – Sensor reading and integration workflow
- `dataset_creation.ipynb` – Dataset generation and experimentation
- `healguard_sensor_dataset.csv` – Sensor dataset
- `isolation_forest_v2.pkl` – Saved machine learning model

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Shwetaw-21/Heal-Guard.git
cd Heal-Guard
```

### 2. Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn plotly mysql-connector-python joblib
```

### 3. Configure MySQL

Create the MySQL database required by the application and configure your database connection details.

Set the MySQL password as an environment variable before running the application.

**Windows PowerShell:**

```powershell
$env:MYSQL_PASSWORD="your_mysql_password"
```

### 4. Run the dashboard

```bash
python -m streamlit run dashboard.py
```

The dashboard should open in your browser.

## ⚠️ Disclaimer

HealGuard is an academic prototype developed for educational and experimental purposes. Sensor calibration and validation are pending. The system is not clinically validated and should not be used to diagnose, treat or make medical decisions.

## 👩‍💻 Developer

**Shweta Wagh**  
Final-Year B.Tech IT Student

GitHub: [Shwetaw-21](https://github.com/Shwetaw-21)