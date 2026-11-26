# OutbreakZero (আউটব্ৰেক জিৰ')
### Smart Community Health Monitoring & Early Warning System for Water-Borne Diseases in Rural Northeast India

**Ministry of Development of North Eastern Region | Ministry of Health & Family Welfare | Ministry of Jal Shakti**

---

## 🌟 Executive Overview
**OutbreakZero** is an AI/ML-driven, IoT-integrated, and multilingual smart community health surveillance and early warning platform engineered to predict, detect, and prevent water-borne disease outbreaks (Acute Diarrheal Disease, Cholera, Typhoid, and Hepatitis A/E) in remote, hilly, and flood-prone communities across the 8 Northeastern states of India (**Assam, Meghalaya, Tripura, Mizoram, Manipur, Nagaland, Arunachal Pradesh, and Sikkim**).

---

## 🚀 Key Features

### 1. 🧠 AI/ML Outbreak Prediction & Epidemiological Anomaly Engine
- **Outbreak Risk Classifier**: Gradient-boosted and Random Forest models assessing 7-day symptom spikes, turbidity (NTU), fecal coliform levels, pH, rainfall surges, and flood vulnerability indices.
- **Water Quality Index (WQI) Calculator**: Standardized according to **BIS 10500:2012** and WHO drinking water standards (categorized from Grade A - Excellent to Grade E - Critical Biohazard).
- **$R_0$ Transmission Index & Resource Forecaster**: Automatically calculates projected pathogen transmission rates and prescribes exact medical supply packages (ORS sachets, Halogen/Chlorine tablets, IV Ringer Lactate fluids, and mobile water testing vans).

### 2. 🗺️ District Health & Jal Shakti Command Center
- **Interactive Leaflet GIS Map**: Displays geocoded community ring wells, deep tube wells, JJM piped supply points, primary health centers (PHCs), active patient clusters, and outbreak risk zones with glowing dynamic pulse indicators.
- **Early Warning Alert Broadcaster**: Generates instant emergency advisories and simulates cellular SMS and WhatsApp blasts to registered ASHA supervisors, medical officers, and village *Gaonburhas* (headmen).
- **Visual Analytics**: Interactive Chart.js graphs for weekly symptom surges across NER districts and WQI breakdown across water source topologies.

### 3. 🩺 ASHA Worker & Community Field App (PWA & Offline-First)
- **Offline-First Data Ingestion**: Employs `localStorage` and `IndexedDB` caching to queue symptom submissions and test logs in remote areas without internet; automatically batch-synchronizes when connectivity is restored.
- **Rapid Clinical Symptom Triage**: Fast entry of clinical indicators (watery diarrhea, rice-water stools, step-ladder fever, jaundice) with automated provisional condition mapping.
- **Field Rapid Test Kit Color Comparator**: Interactive colorimetric visual strip matcher for pH and H2S/Coliform test strips.
- **Community Emergency SOS**: One-touch alert dispatch for sudden turbidity or contamination spikes.

### 4. 📢 8 Northeast Languages Supported (Multilingual Voice & Text Hub)
- **Languages**: English, অসমীয়া (Assamese), বাংলা (Bengali), Khasi (Meghalaya), Mizo (Mizoram), Bodo (বড়ো), Meitei (Manipuri), and हिन्दी (Hindi).
- **Audio-Guided Prevention Voice Guides**: Synthesizes spoken hygiene guidelines (boil-water rules, home ORS preparation, flood-time well disinfection) for illiterate community members and volunteers.

---

## 🏗️ Technical Architecture

```
                               ┌──────────────────────────────────────────────┐
                               │   ASHA Mobile App / Community Web Portal     │
                               │  - Multilingual (8 NER Languages)            │
                               │  - Offline-First Sync Queue (IndexedDB/Local)│
                               │  - Rapid Symptom Logger & Water Kit Scanner  │
                               └──────────────────────┬───────────────────────┘
                                                      │ (HTTP / Offline Batch Sync)
                                                      ▼
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                FastAPI Central Backend Server                                   │
│  - REST Endpoints for Cases, Water Telemetry, Hotspots, Alerts, and Resources                   │
├────────────────────────────────────────┬────────────────────────────────────────────────────────┤
│           AI/ML Analytics Core         │                Surveillance Data Store                 │
│  - Outbreak Risk Classifier (RF)       │  - 8 NER States & 25+ Districts                        │
│  - WQI BIS 10500 Engine                │  - GeoJSON Water Points & PHC Facilities               │
│  - Spatial Cluster & Anomaly Detector  │  - IoT Sensor Telemetry Stream                         │
│  - Resource Allocation Optimizer       │  - Stockpile & Deployment Tracking                     │
└────────────────────────────────────────┴────────────────────────────────────────────────────────┘
                                                      │ (GeoJSON / Alerts Stream)
                                                      ▼
                               ┌──────────────────────────────────────────────┐
                               │   Jal Shakti & MoHFW Command Dashboard       │
                               │  - Leaflet GIS Geospatial Map                │
                               │  - Real-time Alert & SMS Broadcaster         │
                               │  - Chart.js Disease Trends & WQI Breakdown   │
                               │  - Emergency Logistics & Consignment Deploy  │
                               └──────────────────────────────────────────────┘
```

---

## 📦 Installation & Local Execution

### Prerequisites
- Python 3.10+ (Tested on Python 3.12)
- Modern web browser (Chrome, Edge, Firefox, Safari)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Automated Pytest Test Suite
```bash
python -m pytest test_system.py -v
```

### Step 3: Launch FastAPI Server
```bash
python main.py
```
Or with uvicorn:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Step 4: Open the Web Application
Open your browser and navigate to:
```
http://localhost:8000
```
Interactive API Swagger Docs:
```
http://localhost:8000/docs
```

---

## 🧪 REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/stats` | Regional surveillance totals, active alerts, and stockpile |
| `GET` | `/api/districts` | List of NER districts, population, and flood indices |
| `GET` | `/api/water-sources` | Monitored water points with latest WQI and telemetry |
| `POST` | `/api/health-reports` | Ingest single clinical symptom report |
| `POST` | `/api/health-reports/batch` | Batch sync queued offline field reports |
| `POST` | `/api/water-quality` | Log rapid test kit or IoT telemetry & auto-evaluate risk |
| `POST` | `/api/predict/outbreak` | AI model outbreak risk prediction & resource packages |
| `POST` | `/api/predict/wqi` | Compute Water Quality Index according to BIS standards |
| `GET` | `/api/hotspots` | Spatial outbreak clusters and GeoJSON map data |
| `POST` | `/api/alerts/broadcast` | Transmit cellular SMS / WhatsApp emergency alerts |
| `GET` | `/api/resources` | Medical supply depot stocks and deployed kits |
| `POST` | `/api/resources/deploy` | Dispatch ORS, Chlorine tablets, and IV fluids to district |
| `GET` | `/api/sensors` | Live IoT sensor telemetry nodes |
| `POST` | `/api/sensors/simulate-pulse` | Trigger simulated telemetry fluctuations or contamination surge |

---

## 🛡️ License & Acknowledgements
Developed for the **Ministry of Development of North Eastern Region (MDoNER)**, in alignment with the **Jal Jeevan Mission (JJM)**, **National Health Mission (NHM)**, and **Integrated Disease Surveillance Programme (IDSP)**.
