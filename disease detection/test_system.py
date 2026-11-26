"""
JalSuraksha NER - Automated Pytest Test Suite
Tests AI/ML outbreak models, Water Quality Index (WQI) accuracy,
FastAPI REST API endpoints, offline batch ingestion, and alert dispatchers.
"""

import pytest
from fastapi.testclient import TestClient
from ml_engine import ml_engine
from main import app
from data_store import db

client = TestClient(app)

# --- 1. ML Engine & Epidemiological Model Tests ---

def test_ml_model_initialization():
    """Verify ML models are trained and feature dimensions match."""
    assert ml_engine.is_trained is True
    assert ml_engine.risk_classifier is not None
    assert ml_engine.disease_classifier is not None
    assert len(ml_engine.feature_cols) == 13

def test_wqi_calculation_safe_water():
    """Test WQI on clean potable spring water (Grade A / Excellent)."""
    result = ml_engine.calculate_wqi(
        turbidity=1.2,
        ph=7.2,
        tds=120.0,
        coliform=0.0,
        free_chlorine=0.3,
        dissolved_oxygen=6.5
    )
    assert result["grade"] == "A"
    assert result["is_potable"] is True
    assert result["wqi_score"] <= 35

def test_wqi_calculation_hazardous_water():
    """Test WQI on highly contaminated flood water (Grade E / Critical)."""
    result = ml_engine.calculate_wqi(
        turbidity=45.0,
        ph=5.6,
        tds=600.0,
        coliform=150.0,
        free_chlorine=0.0,
        dissolved_oxygen=2.5
    )
    assert result["grade"] in ["D", "E"]
    assert result["is_potable"] is False
    assert result["wqi_score"] > 80

def test_outbreak_risk_prediction():
    """Test AI model prediction under severe flood and cholera symptoms."""
    input_data = {
        "symptom_count_7d": 35,
        "water_turbidity_ntu": 40.0,
        "water_ph": 5.8,
        "water_coliform_cfu": 95.0,
        "water_tds_ppm": 420.0,
        "water_free_chlorine_ppm": 0.0,
        "rainfall_7d_mm": 220.0,
        "flood_risk_index": 0.85,
        "temperature_c": 29.0,
        "sanitation_coverage_pct": 40.0,
        "fever_ratio": 0.3,
        "vomiting_ratio": 0.65,
        "jaundice_ratio": 0.05
    }
    pred = ml_engine.predict_outbreak(input_data)
    assert "risk_level" in pred
    assert pred["risk_level"] in [2, 3] # High or Critical
    assert pred["r0_transmission_index"] > 1.2
    assert pred["resource_recommendations"]["ors_sachets_needed"] > 100
    assert pred["resource_recommendations"]["chlorine_halogen_tablets"] > 100

# --- 2. FastAPI Endpoint Tests ---

def test_get_stats_endpoint():
    res = client.get("/api/stats")
    assert res.status_code == 200
    data = res.json()
    assert "total_water_points" in data
    assert "active_alerts_count" in data
    assert "total_ors_stock" in data
    assert data["total_water_points"] >= 5

def test_get_districts_endpoint():
    res = client.get("/api/districts")
    assert res.status_code == 200
    districts = res.json()
    assert len(districts) >= 8
    assert any(d["district"] == "Kamrup Rural" for d in districts)
    assert any(d["district"] == "East Khasi Hills" for d in districts)

def test_post_single_health_report():
    report_payload = {
        "patient_name": "Dipankar Hazarika",
        "age": 32,
        "gender": "Male",
        "village": "Majuli Garmur",
        "district": "Majuli (River Island)",
        "state": "Assam",
        "primary_water_source": "Garmur Satra Tube Well",
        "symptoms": ["Rice-water diarrhea", "Vomiting", "Severe Dehydration"],
        "symptom_onset_days": 1,
        "severity": "Critical",
        "asha_worker_id": "ASHA-TEST-01"
    }
    res = client.post("/api/health-reports", json=report_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert "Cholera" in data["report"]["suspected_condition"]
    assert data["report"]["patient_name"] == "Dipankar Hazarika"

def test_post_batch_offline_health_reports():
    """Test synchronization of multiple reports queued while ASHA mobile device was offline."""
    batch_payload = {
        "reports": [
            {
                "patient_name": "Offline Patient A",
                "age": 14,
                "gender": "Female",
                "village": "Hajo Rural",
                "district": "Kamrup Rural",
                "primary_water_source": "Hajo Community Ring Well #3",
                "symptoms": ["Watery Diarrhea", "Fever"],
                "symptom_onset_days": 2,
                "severity": "Moderate"
            },
            {
                "patient_name": "Offline Patient B",
                "age": 52,
                "gender": "Male",
                "village": "Hajo Rural",
                "district": "Kamrup Rural",
                "primary_water_source": "Hajo Community Ring Well #3",
                "symptoms": ["Jaundice", "Yellowing of eyes", "Fatigue"],
                "symptom_onset_days": 5,
                "severity": "Moderate"
            }
        ]
    }
    res = client.post("/api/health-reports/batch", json=batch_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert data["synced_count"] == 2

def test_post_water_quality_test():
    quality_payload = {
        "water_source_id": "ws-001",
        "method": "Field Rapid Test Kit",
        "turbidity_ntu": 32.5,
        "ph": 6.1,
        "tds_ppm": 340.0,
        "coliform_cfu": 78.0,
        "free_chlorine_ppm": 0.01,
        "dissolved_oxygen_mg_l": 4.2
    }
    res = client.post("/api/water-quality", json=quality_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert "wqi_score" in data["analysis"]
    assert data["analysis"]["wqi_score"] > 80

def test_get_hotspots_endpoint():
    res = client.get("/api/hotspots")
    assert res.status_code == 200
    data = res.json()
    assert "hotspots" in data
    assert "water_sources" in data
    assert "health_facilities" in data

def test_alert_broadcast_transmission():
    broadcast_payload = {
        "alert_id": "ALT-NER-9901",
        "channel": "SMS & WhatsApp",
        "target_role": "All ASHA Workers & District PHCs",
        "custom_advisory": "Urgent boil water order issued for Majuli."
    }
    res = client.post("/api/alerts/broadcast", json=broadcast_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert data["broadcast"]["recipient_count"] > 0

def test_deploy_resources():
    deploy_payload = {
        "district_name": "Kamrup Rural",
        "ors_sachets": 1200,
        "chlorine_tablets": 400,
        "iv_fluids": 100,
        "testing_kits": 30,
        "mobile_van": 1
    }
    res = client.post("/api/resources/deploy", json=deploy_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert data["deployed_district"]["ors"] >= 1200

def test_iot_sensor_simulate_pulse():
    res = client.post("/api/sensors/simulate-pulse?sensor_id=IOT-NODE-KAMRUP-01&surge_contamination=false")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "success"
    assert "sensor" in data
