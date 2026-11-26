"""
JalSuraksha NER - Seeded In-Memory & File-backed Data Store
Contains initial databases for Northeast Indian districts, Primary Health Centers (PHCs),
village water sources, IoT sensor nodes, symptom records, early warnings, and multilingual content.
"""

from typing import List, Dict, Any
from datetime import datetime, timedelta
import uuid

class DataStore:
    def __init__(self):
        self.districts = self._init_districts()
        self.water_sources = self._init_water_sources()
        self.health_facilities = self._init_health_facilities()
        self.health_reports = self._init_health_reports()
        self.water_quality_logs = self._init_water_quality_logs()
        self.iot_sensors = self._init_iot_sensors()
        self.alerts = self._init_alerts()
        self.resource_inventory = self._init_resources()
        self.education_modules = self._init_education_modules()
        self.sms_broadcast_history = []

    def _init_districts(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "assam-kamrup",
                "state": "Assam",
                "district": "Kamrup Rural",
                "lat": 26.3121,
                "lng": 91.5978,
                "population": 1517542,
                "flood_prone": True,
                "monsoon_risk_index": 0.85
            },
            {
                "id": "assam-majuli",
                "state": "Assam",
                "district": "Majuli (River Island)",
                "lat": 26.9634,
                "lng": 94.2185,
                "population": 167304,
                "flood_prone": True,
                "monsoon_risk_index": 0.95
            },
            {
                "id": "assam-cachar",
                "state": "Assam",
                "district": "Cachar (Barak Valley)",
                "lat": 24.8333,
                "lng": 92.7789,
                "population": 1736617,
                "flood_prone": True,
                "monsoon_risk_index": 0.88
            },
            {
                "id": "meghalaya-east-khasi",
                "state": "Meghalaya",
                "district": "East Khasi Hills",
                "lat": 25.5788,
                "lng": 91.8933,
                "population": 825922,
                "flood_prone": False,
                "monsoon_risk_index": 0.78
            },
            {
                "id": "meghalaya-west-garo",
                "state": "Meghalaya",
                "district": "West Garo Hills",
                "lat": 25.5141,
                "lng": 90.2032,
                "population": 643291,
                "flood_prone": True,
                "monsoon_risk_index": 0.82
            },
            {
                "id": "tripura-west",
                "state": "Tripura",
                "district": "West Tripura",
                "lat": 23.8315,
                "lng": 91.2868,
                "population": 918200,
                "flood_prone": True,
                "monsoon_risk_index": 0.72
            },
            {
                "id": "tripura-dhalai",
                "state": "Tripura",
                "district": "Dhalai",
                "lat": 23.8438,
                "lng": 91.9004,
                "population": 378230,
                "flood_prone": False,
                "monsoon_risk_index": 0.68
            },
            {
                "id": "mizoram-aizawl",
                "state": "Mizoram",
                "district": "Aizawl",
                "lat": 23.7271,
                "lng": 92.7176,
                "population": 400309,
                "flood_prone": False,
                "monsoon_risk_index": 0.65
            },
            {
                "id": "manipur-imphal-west",
                "state": "Manipur",
                "district": "Imphal West",
                "lat": 24.8170,
                "lng": 93.9368,
                "population": 517992,
                "flood_prone": True,
                "monsoon_risk_index": 0.75
            },
            {
                "id": "nagaland-kohima",
                "state": "Nagaland",
                "district": "Kohima",
                "lat": 25.6751,
                "lng": 94.1086,
                "population": 267988,
                "flood_prone": False,
                "monsoon_risk_index": 0.60
            },
            {
                "id": "arunachal-papum-pare",
                "state": "Arunachal Pradesh",
                "district": "Papum Pare",
                "lat": 27.1004,
                "lng": 93.6166,
                "population": 176573,
                "flood_prone": True,
                "monsoon_risk_index": 0.70
            },
            {
                "id": "sikkim-east",
                "state": "Sikkim",
                "district": "Gangtok (East Sikkim)",
                "lat": 27.3314,
                "lng": 88.6138,
                "population": 283583,
                "flood_prone": False,
                "monsoon_risk_index": 0.55
            }
        ]

    def _init_water_sources(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "ws-001",
                "name": "Hajo Community Ring Well #3",
                "type": "Open Ring Well",
                "district": "Kamrup Rural",
                "state": "Assam",
                "lat": 26.2485,
                "lng": 91.5271,
                "served_population": 850,
                "status": "Contaminated",
                "last_tested": (datetime.now() - timedelta(hours=4)).isoformat(),
                "latest_turbidity": 28.4,
                "latest_ph": 6.2,
                "latest_coliform": 88.0,
                "latest_wqi": 94.5,
                "sensor_connected": True
            },
            {
                "id": "ws-002",
                "name": "Garmur Satra Tube Well",
                "type": "Deep Tube Well",
                "district": "Majuli (River Island)",
                "state": "Assam",
                "lat": 26.9740,
                "lng": 94.2380,
                "served_population": 1200,
                "status": "Critical",
                "last_tested": (datetime.now() - timedelta(hours=1)).isoformat(),
                "latest_turbidity": 45.2,
                "latest_ph": 5.8,
                "latest_coliform": 140.0,
                "latest_wqi": 118.0,
                "sensor_connected": True
            },
            {
                "id": "ws-003",
                "name": "Sohra Cherrapunjee Spring Intake",
                "type": "Natural Spring / Gravity Piped",
                "district": "East Khasi Hills",
                "state": "Meghalaya",
                "lat": 25.2702,
                "lng": 91.7323,
                "served_population": 650,
                "status": "Safe",
                "last_tested": (datetime.now() - timedelta(hours=6)).isoformat(),
                "latest_turbidity": 2.1,
                "latest_ph": 7.4,
                "latest_coliform": 2.0,
                "latest_wqi": 24.2,
                "sensor_connected": True
            },
            {
                "id": "ws-004",
                "name": "Bishalgarh Community Pond (Pokhir)",
                "type": "Community Pond",
                "district": "West Tripura",
                "state": "Tripura",
                "lat": 23.6841,
                "lng": 91.3142,
                "served_population": 920,
                "status": "Warning",
                "last_tested": (datetime.now() - timedelta(hours=8)).isoformat(),
                "latest_turbidity": 16.5,
                "latest_ph": 6.8,
                "latest_coliform": 42.0,
                "latest_wqi": 78.4,
                "sensor_connected": False
            },
            {
                "id": "ws-005",
                "name": "Tura Rongram Stream Intake",
                "type": "Stream / River Intake",
                "district": "West Garo Hills",
                "state": "Meghalaya",
                "lat": 25.5901,
                "lng": 90.2842,
                "served_population": 1100,
                "status": "Warning",
                "last_tested": (datetime.now() - timedelta(hours=12)).isoformat(),
                "latest_turbidity": 19.8,
                "latest_ph": 6.5,
                "latest_coliform": 55.0,
                "latest_wqi": 82.1,
                "sensor_connected": True
            },
            {
                "id": "ws-006",
                "name": "Silchar Sonai JJM Piped Scheme",
                "type": "Jal Jeevan Mission Piped",
                "district": "Cachar (Barak Valley)",
                "state": "Assam",
                "lat": 24.7121,
                "lng": 92.8943,
                "served_population": 2400,
                "status": "Safe",
                "last_tested": (datetime.now() - timedelta(hours=2)).isoformat(),
                "latest_turbidity": 1.4,
                "latest_ph": 7.3,
                "latest_coliform": 0.0,
                "latest_wqi": 18.5,
                "sensor_connected": True
            },
            {
                "id": "ws-007",
                "name": "Durtlang Mountain Reservoir",
                "type": "Rainwater / Mountain Reservoir",
                "district": "Aizawl",
                "state": "Mizoram",
                "lat": 23.7745,
                "lng": 92.7380,
                "served_population": 1400,
                "status": "Safe",
                "last_tested": (datetime.now() - timedelta(hours=5)).isoformat(),
                "latest_turbidity": 2.8,
                "latest_ph": 7.1,
                "latest_coliform": 4.0,
                "latest_wqi": 28.7,
                "sensor_connected": True
            },
            {
                "id": "ws-008",
                "name": "Nambol River Bank Well",
                "type": "Riverbank Shallow Well",
                "district": "Imphal West",
                "state": "Manipur",
                "lat": 24.7088,
                "lng": 93.8421,
                "served_population": 780,
                "status": "Contaminated",
                "last_tested": (datetime.now() - timedelta(hours=3)).isoformat(),
                "latest_turbidity": 22.0,
                "latest_ph": 6.3,
                "latest_coliform": 72.0,
                "latest_wqi": 89.2,
                "sensor_connected": False
            }
        ]

    def _init_health_facilities(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "phc-01",
                "name": "Hajo Model Primary Health Centre (PHC)",
                "district": "Kamrup Rural",
                "state": "Assam",
                "lat": 26.2512,
                "lng": 91.5310,
                "beds": 20,
                "mo_in_charge": "Dr. Pranjal Barman",
                "phone": "+91-94350-12345"
            },
            {
                "id": "phc-02",
                "name": "Kamalabari Riverine PHC",
                "district": "Majuli (River Island)",
                "state": "Assam",
                "lat": 26.9421,
                "lng": 94.1850,
                "beds": 12,
                "mo_in_charge": "Dr. Mousumi Saikia",
                "phone": "+91-94351-67890"
            },
            {
                "id": "phc-03",
                "name": "Cherrapunjee Community Health Centre (CHC)",
                "district": "East Khasi Hills",
                "state": "Meghalaya",
                "lat": 25.2810,
                "lng": 91.7250,
                "beds": 30,
                "mo_in_charge": "Dr. L. Khongwir",
                "phone": "+91-98620-45678"
            },
            {
                "id": "phc-04",
                "name": "Bishalgarh Sub-Divisional Hospital",
                "district": "West Tripura",
                "state": "Tripura",
                "lat": 23.6890,
                "lng": 91.3190,
                "beds": 50,
                "mo_in_charge": "Dr. S. Debbarma",
                "phone": "+91-94361-98765"
            }
        ]

    def _init_health_reports(self) -> List[Dict[str, Any]]:
        now = datetime.now()
        return [
            {
                "id": "rep-" + str(uuid.uuid4())[:8],
                "reported_at": (now - timedelta(hours=2)).isoformat(),
                "patient_name": "Ramen Das",
                "age": 28,
                "gender": "Male",
                "village": "Hajo Sualkuchi Sector",
                "district": "Kamrup Rural",
                "state": "Assam",
                "primary_water_source": "Hajo Community Ring Well #3",
                "symptoms": ["Severe watery diarrhea", "Vomiting", "Dehydration", "Abdominal cramps"],
                "symptom_onset_days": 1,
                "suspected_condition": "Cholera (Vibrio cholerae)",
                "severity": "Severe",
                "asha_worker_id": "ASHA-AS-042",
                "asha_worker_name": "Anima Kalita",
                "status": "Admitted to PHC"
            },
            {
                "id": "rep-" + str(uuid.uuid4())[:8],
                "reported_at": (now - timedelta(hours=3)).isoformat(),
                "patient_name": "Dipali Das",
                "age": 7,
                "gender": "Female",
                "village": "Hajo Sualkuchi Sector",
                "district": "Kamrup Rural",
                "state": "Assam",
                "primary_water_source": "Hajo Community Ring Well #3",
                "symptoms": ["Acute watery diarrhea", "High Fever", "Vomiting"],
                "symptom_onset_days": 2,
                "suspected_condition": "Acute Diarrheal Disease (ADD)",
                "severity": "Moderate",
                "asha_worker_id": "ASHA-AS-042",
                "asha_worker_name": "Anima Kalita",
                "status": "Treated with ORS & Zinc"
            },
            {
                "id": "rep-" + str(uuid.uuid4())[:8],
                "reported_at": (now - timedelta(hours=5)).isoformat(),
                "patient_name": "Bhaben Nath",
                "age": 45,
                "gender": "Male",
                "village": "Garmur Village",
                "district": "Majuli (River Island)",
                "state": "Assam",
                "primary_water_source": "Garmur Satra Tube Well",
                "symptoms": ["Rice-water diarrhea", "Muscle cramps", "Severe weakness", "Sunken eyes"],
                "symptom_onset_days": 1,
                "suspected_condition": "Cholera (Vibrio cholerae)",
                "severity": "Critical",
                "asha_worker_id": "ASHA-AS-108",
                "asha_worker_name": "Rina Payeng",
                "status": "Emergency IV Fluids Started"
            },
            {
                "id": "rep-" + str(uuid.uuid4())[:8],
                "reported_at": (now - timedelta(hours=7)).isoformat(),
                "patient_name": "Lalremruati",
                "age": 19,
                "gender": "Female",
                "village": "Durtlang North",
                "district": "Aizawl",
                "state": "Mizoram",
                "primary_water_source": "Durtlang Mountain Reservoir",
                "symptoms": ["Step-ladder fever", "Loss of appetite", "Headache"],
                "symptom_onset_days": 4,
                "suspected_condition": "Typhoid (Salmonella enterica)",
                "severity": "Moderate",
                "asha_worker_id": "ASHA-MZ-019",
                "asha_worker_name": "Zonunsangi",
                "status": "Under Home Isolation"
            },
            {
                "id": "rep-" + str(uuid.uuid4())[:8],
                "reported_at": (now - timedelta(hours=10)).isoformat(),
                "patient_name": "Nongthombam Tomba",
                "age": 34,
                "gender": "Male",
                "village": "Nambol Awang Leikai",
                "district": "Imphal West",
                "state": "Manipur",
                "primary_water_source": "Nambol River Bank Well",
                "symptoms": ["Yellowing of eyes / Jaundice", "Dark urine", "Nausea", "Fatigue"],
                "symptom_onset_days": 5,
                "suspected_condition": "Hepatitis A / E",
                "severity": "Moderate",
                "asha_worker_id": "ASHA-MN-077",
                "asha_worker_name": "M. Memcha Devi",
                "status": "Sample Sent to Lab"
            }
        ]

    def _init_water_quality_logs(self) -> List[Dict[str, Any]]:
        now = datetime.now()
        return [
            {
                "id": "wql-" + str(uuid.uuid4())[:8],
                "water_source_id": "ws-001",
                "source_name": "Hajo Community Ring Well #3",
                "recorded_at": (now - timedelta(hours=4)).isoformat(),
                "method": "IoT Probe Telemetry",
                "turbidity_ntu": 28.4,
                "ph": 6.2,
                "tds_ppm": 380,
                "coliform_cfu": 88.0,
                "free_chlorine_ppm": 0.02,
                "dissolved_oxygen_mg_l": 4.1,
                "wqi_score": 94.5,
                "grade": "D",
                "status": "Unsafe (High Bacterial Risk)"
            },
            {
                "id": "wql-" + str(uuid.uuid4())[:8],
                "water_source_id": "ws-002",
                "source_name": "Garmur Satra Tube Well",
                "recorded_at": (now - timedelta(hours=1)).isoformat(),
                "method": "Field Rapid Test Kit (H2S Strip)",
                "turbidity_ntu": 45.2,
                "ph": 5.8,
                "tds_ppm": 460,
                "coliform_cfu": 140.0,
                "free_chlorine_ppm": 0.0,
                "dissolved_oxygen_mg_l": 3.4,
                "wqi_score": 118.0,
                "grade": "E",
                "status": "Critical Biohazard"
            }
        ]

    def _init_iot_sensors(self) -> List[Dict[str, Any]]:
        return [
            {
                "sensor_id": "IOT-NODE-KAMRUP-01",
                "water_source_id": "ws-001",
                "location": "Hajo Well, Kamrup",
                "battery_pct": 87,
                "signal_rssi": -68,
                "online": True,
                "last_pulse": datetime.now().isoformat(),
                "turbidity_ntu": 28.4,
                "ph": 6.2,
                "tds_ppm": 380,
                "temp_c": 27.5
            },
            {
                "sensor_id": "IOT-NODE-MAJULI-02",
                "water_source_id": "ws-002",
                "location": "Garmur Satra, Majuli",
                "battery_pct": 74,
                "signal_rssi": -79,
                "online": True,
                "last_pulse": datetime.now().isoformat(),
                "turbidity_ntu": 45.2,
                "ph": 5.8,
                "tds_ppm": 460,
                "temp_c": 28.2
            },
            {
                "sensor_id": "IOT-NODE-KHASI-03",
                "water_source_id": "ws-003",
                "location": "Sohra Intake, Meghalaya",
                "battery_pct": 95,
                "signal_rssi": -62,
                "online": True,
                "last_pulse": datetime.now().isoformat(),
                "turbidity_ntu": 2.1,
                "ph": 7.4,
                "tds_ppm": 95,
                "temp_c": 19.4
            },
            {
                "sensor_id": "IOT-NODE-CACHAR-04",
                "water_source_id": "ws-006",
                "location": "Silchar JJM Line, Assam",
                "battery_pct": 91,
                "signal_rssi": -65,
                "online": True,
                "last_pulse": datetime.now().isoformat(),
                "turbidity_ntu": 1.4,
                "ph": 7.3,
                "tds_ppm": 140,
                "temp_c": 26.0
            }
        ]

    def _init_alerts(self) -> List[Dict[str, Any]]:
        now = datetime.now()
        return [
            {
                "id": "ALT-NER-9901",
                "level": "CRITICAL",
                "badge": "CRITICAL OUTBREAK WARNING",
                "color": "#ef4444",
                "title": "Severe Cholera Threat & Fecal Contamination Detected",
                "location": "Garmur Satra, Majuli Island (Assam)",
                "water_source": "Garmur Satra Tube Well",
                "affected_population_estimate": 320,
                "timestamp": (now - timedelta(minutes=45)).isoformat(),
                "trigger_reason": "WQI score 118 (Critical E.coli load >140 CFU) coinciding with 4 acute diarrhea admissions.",
                "action_required": "1. Issue immediate boil-water order via ASHA SMS. 2. Seal tube well. 3. Dispatch mobile water tanker + 500 ORS sachets.",
                "status": "Active",
                "sms_dispatched": True
            },
            {
                "id": "ALT-NER-9902",
                "level": "HIGH",
                "badge": "HIGH RISK ADVISORY",
                "color": "#f97316",
                "title": "Post-Monsoon Turbidity Spike & Diarrhea Cluster",
                "location": "Hajo Rural Sector, Kamrup (Assam)",
                "water_source": "Hajo Community Ring Well #3",
                "affected_population_estimate": 180,
                "timestamp": (now - timedelta(hours=2)).isoformat(),
                "trigger_reason": "High turbidity (28.4 NTU) with low pH (6.2) and 3 pediatric diarrheal cases reported within 24 hours.",
                "action_required": "Supply halogen chlorine purification tablets and inspect drainage runoff around ring well.",
                "status": "Active",
                "sms_dispatched": True
            },
            {
                "id": "ALT-NER-9903",
                "level": "MODERATE",
                "badge": "WATER QUALITY WATCH",
                "color": "#f59e0b",
                "title": "Elevated Coliform Count in Community Pond",
                "location": "Bishalgarh, West Tripura",
                "water_source": "Bishalgarh Community Pond",
                "affected_population_estimate": 90,
                "timestamp": (now - timedelta(hours=6)).isoformat(),
                "trigger_reason": "Coliform count rose from 12 to 42 CFU/100ml after localized heavy downpour.",
                "action_required": "Advise villagers to boil pond water for at least 5 minutes before domestic cooking.",
                "status": "Active",
                "sms_dispatched": False
            }
        ]

    def _init_resources(self) -> Dict[str, Any]:
        return {
            "warehouse_location": "Guwahati Central Health Depot & Regional Hubs",
            "stock": {
                "ors_sachets": 45000,
                "chlorine_halogen_tablets_100s": 12000,
                "iv_ringer_lactate_500ml": 6800,
                "rapid_water_testing_kits": 1500,
                "mobile_water_purification_vans": 8,
                "asha_field_triage_kits": 450
            },
            "deployed": {
                "kamrup_rural": {"ors": 1800, "chlorine_tablets": 600, "iv_fluids": 250, "testing_kits": 40},
                "majuli_island": {"ors": 2400, "chlorine_tablets": 900, "iv_fluids": 400, "testing_kits": 60, "mobile_van": 1},
                "west_tripura": {"ors": 900, "chlorine_tablets": 300, "iv_fluids": 80, "testing_kits": 25}
            }
        }

    def _init_education_modules(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "edu-01",
                "title": "Clean Water & Safe Storage (পানী শোধন আৰু সংৰক্ষণ)",
                "category": "Water Safety",
                "languages": ["English", "অসমীয়া (Assamese)", "বাংলা (Bengali)", "Khasi", "Mizo", "Bodo", "Manipuri", "Hindi"],
                "audio_available": True,
                "summary": "Step-by-step rules for boiling water, chlorine tablet dosages (1 tablet per 20 Liters), and keeping clean vessel covers.",
                "key_points": [
                    "Boil water vigorously for a rolling 3-5 minutes before drinking.",
                    "Use 1 Halogen (Chlorine) tablet per 20L bucket; wait 30 minutes before drinking.",
                    "Store drinking water in narrow-mouthed vessels with a clean ladle or tap.",
                    "Never consume untreated flood or stream runoff."
                ]
            },
            {
                "id": "edu-02",
                "title": "Immediate Diarrhea First-Aid & Home ORS (ঘৰুৱা অ' আৰ এছ প্ৰস্তুতি)",
                "category": "Emergency First Aid",
                "languages": ["English", "অসমীয়া (Assamese)", "বাংলা (Bengali)", "Khasi", "Mizo", "Bodo", "Manipuri", "Hindi"],
                "audio_available": True,
                "summary": "How to mix commercial ORS or prepare emergency sugar-salt solution (6 tsp sugar + 1/2 tsp salt in 1 liter clean water).",
                "key_points": [
                    "Dissolve 1 entire ORS packet in 1 liter of clean, boiled water.",
                    "Administer 1 glass of ORS after every loose stool.",
                    "For infants: Continue breastfeeding alongside Zinc tablet supplementation for 14 days.",
                    "Danger signs: Extreme thirst, lethargy, sunken eyes, inability to drink -> Rush to PHC immediately."
                ]
            },
            {
                "id": "edu-03",
                "title": "Sanitation & Flood-time Hygiene (বানপানীৰ সময়ত স্বাস্থ্যবিধি)",
                "category": "Sanitation",
                "languages": ["English", "অসমীয়া (Assamese)", "বাংলা (Bengali)", "Khasi", "Mizo", "Bodo", "Manipuri", "Hindi"],
                "audio_available": True,
                "summary": "Protecting ring wells from latrine soak-pit runoff during Northeast monsoon downpours.",
                "key_points": [
                    "Maintain at least 15 meters distance between toilets and drinking wells.",
                    "Elevate well aprons above highest known flood levels.",
                    "Wash hands with soap for 20 seconds before preparing food and after defecation.",
                    "Disinfect well walls with bleaching powder (30g per 1000L) after floodwaters recede."
                ]
            }
        ]

# Global singleton
db = DataStore()
