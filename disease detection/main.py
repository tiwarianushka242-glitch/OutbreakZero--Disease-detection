"""
JalSuraksha NER - Main FastAPI Backend Server
Smart Health Surveillance and Outbreak Early Warning Platform for Northeast India.
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
import uvicorn
from datetime import datetime
import os
import uuid

from ml_engine import ml_engine
from data_store import db

app = FastAPI(
    title="OutbreakZero API",
    description="Smart Community Health Monitoring & Early Warning System for Water-Borne Diseases in Rural Northeast India",
    version="1.0.0"
)

# Enable CORS for cross-origin frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Data Models ---

class HealthReportInput(BaseModel):
    patient_name: str
    age: int
    gender: str
    village: str
    district: str
    state: str = "Assam"
    primary_water_source: str
    symptoms: List[str]
    symptom_onset_days: int = 1
    severity: str = "Moderate"
    asha_worker_id: Optional[str] = "ASHA-FIELD-01"
    asha_worker_name: Optional[str] = "Community Volunteer"
    status: Optional[str] = "Reported"

class BatchHealthReportInput(BaseModel):
    reports: List[HealthReportInput]

class WaterQualityInput(BaseModel):
    water_source_id: str
    method: str = "Field Rapid Test Kit"
    turbidity_ntu: float
    ph: float
    tds_ppm: float
    coliform_cfu: float
    free_chlorine_ppm: Optional[float] = 0.0
    dissolved_oxygen_mg_l: Optional[float] = 5.5

class OutbreakPredictionInput(BaseModel):
    symptom_count_7d: int = 15
    water_turbidity_ntu: float = 22.0
    water_ph: float = 6.4
    water_coliform_cfu: float = 45.0
    water_tds_ppm: float = 320.0
    water_free_chlorine_ppm: float = 0.05
    rainfall_7d_mm: float = 120.0
    flood_risk_index: float = 0.45
    temperature_c: float = 28.0
    sanitation_coverage_pct: float = 55.0
    fever_ratio: float = 0.4
    vomiting_ratio: float = 0.45
    jaundice_ratio: float = 0.1

class WQIPredictionInput(BaseModel):
    turbidity: float
    ph: float
    tds: float
    coliform: float
    free_chlorine: Optional[float] = 0.2
    dissolved_oxygen: Optional[float] = 6.0

class AlertBroadcastInput(BaseModel):
    alert_id: str
    channel: str = "SMS & WhatsApp"
    target_role: str = "All ASHA Workers & District PHCs"
    custom_advisory: Optional[str] = None

class ResourceDeployInput(BaseModel):
    district_name: str
    ors_sachets: int = 500
    chlorine_tablets: int = 200
    iv_fluids: int = 50
    testing_kits: int = 10
    mobile_van: int = 0

# --- Helper Functions ---

def auto_evaluate_source_risk(source_id: str, wqi_score: float, coliform: float, turbidity: float):
    """Automatically triggers alerts and updates water source status if quality is dangerous."""
    for ws in db.water_sources:
        if ws["id"] == source_id:
            ws["latest_wqi"] = wqi_score
            ws["latest_turbidity"] = turbidity
            ws["latest_coliform"] = coliform
            ws["last_tested"] = datetime.now().isoformat()
            
            if wqi_score > 100 or coliform > 80:
                ws["status"] = "Critical"
                # Generate new alert if not already open
                new_alert = {
                    "id": f"ALT-AUTO-{str(uuid.uuid4())[:6].upper()}",
                    "level": "CRITICAL",
                    "badge": "AUTOMATED BIOHAZARD ALERT",
                    "color": "#ef4444",
                    "title": f"Dangerous Pathogen Surge in {ws['name']}",
                    "location": f"{ws['district']}, {ws['state']}",
                    "water_source": ws["name"],
                    "affected_population_estimate": ws.get("served_population", 500),
                    "timestamp": datetime.now().isoformat(),
                    "trigger_reason": f"WQI score reached {wqi_score} (Coliform {coliform} CFU/100ml, Turbidity {turbidity} NTU).",
                    "action_required": "1. Dispatch immediate boiling notice. 2. Lock pump handle/seal well. 3. Mobilize emergency chlorinated water tanker.",
                    "status": "Active",
                    "sms_dispatched": False
                }
                db.alerts.insert(0, new_alert)
            elif wqi_score > 70 or coliform > 25 or turbidity > 15:
                ws["status"] = "Warning"
            else:
                ws["status"] = "Safe"
            break

# --- REST Endpoints ---

@app.get("/api/stats")
def get_system_stats():
    total_sources = len(db.water_sources)
    critical_sources = len([w for w in db.water_sources if w["status"] in ["Critical", "Contaminated"]])
    safe_sources = len([w for w in db.water_sources if w["status"] == "Safe"])
    total_reports = len(db.health_reports)
    active_alerts = len([a for a in db.alerts if a["status"] == "Active"])
    critical_alerts = len([a for a in db.alerts if a["level"] == "CRITICAL"])
    
    # Calculate overall regional risk index
    avg_wqi = sum([w.get("latest_wqi", 50) for w in db.water_sources]) / max(total_sources, 1)
    
    return {
        "total_water_points": total_sources,
        "critical_contaminated_sources": critical_sources,
        "safe_sources": safe_sources,
        "total_health_reports": total_reports,
        "active_alerts_count": active_alerts,
        "critical_alerts_count": critical_alerts,
        "regional_average_wqi": round(avg_wqi, 1),
        "districts_covered": len(db.districts),
        "iot_nodes_online": len([s for s in db.iot_sensors if s["online"]]),
        "total_ors_stock": db.resource_inventory["stock"]["ors_sachets"],
        "total_chlorine_stock": db.resource_inventory["stock"]["chlorine_halogen_tablets_100s"]
    }

@app.get("/api/districts")
def get_districts():
    return db.districts

@app.get("/api/water-sources")
def get_water_sources():
    return db.water_sources

@app.post("/api/water-sources")
def add_water_source(source: Dict[str, Any]):
    new_id = f"ws-{len(db.water_sources) + 1:03d}"
    source_entry = {
        "id": new_id,
        "name": source.get("name", "New Water Point"),
        "type": source.get("type", "Deep Tube Well"),
        "district": source.get("district", "Kamrup Rural"),
        "state": source.get("state", "Assam"),
        "lat": float(source.get("lat", 26.2)),
        "lng": float(source.get("lng", 91.5)),
        "served_population": int(source.get("served_population", 500)),
        "status": "Safe",
        "last_tested": datetime.now().isoformat(),
        "latest_turbidity": float(source.get("turbidity", 2.0)),
        "latest_ph": float(source.get("ph", 7.2)),
        "latest_coliform": float(source.get("coliform", 0.0)),
        "latest_wqi": 25.0,
        "sensor_connected": bool(source.get("sensor_connected", False))
    }
    db.water_sources.append(source_entry)
    return {"status": "success", "water_source": source_entry}

@app.get("/api/health-reports")
def get_health_reports(limit: int = 50):
    return db.health_reports[:limit]

@app.post("/api/health-reports")
def submit_health_report(report: HealthReportInput):
    # Determine suspected condition using heuristic / symptom mapping
    symptoms_lower = " ".join(report.symptoms).lower()
    if "jaundice" in symptoms_lower or "yellow" in symptoms_lower:
        suspected = "Hepatitis A / E"
    elif "rice-water" in symptoms_lower or ("vomiting" in symptoms_lower and "severe" in symptoms_lower):
        suspected = "Cholera (Vibrio cholerae)"
    elif "fever" in symptoms_lower and ("step-ladder" in symptoms_lower or report.symptom_onset_days >= 3):
        suspected = "Typhoid (Salmonella enterica)"
    else:
        suspected = "Acute Diarrheal Disease (ADD)"

    entry = {
        "id": f"rep-{str(uuid.uuid4())[:8]}",
        "reported_at": datetime.now().isoformat(),
        "patient_name": report.patient_name,
        "age": report.age,
        "gender": report.gender,
        "village": report.village,
        "district": report.district,
        "state": report.state,
        "primary_water_source": report.primary_water_source,
        "symptoms": report.symptoms,
        "symptom_onset_days": report.symptom_onset_days,
        "suspected_condition": suspected,
        "severity": report.severity,
        "asha_worker_id": report.asha_worker_id,
        "asha_worker_name": report.asha_worker_name,
        "status": report.status or "Logged"
    }
    db.health_reports.insert(0, entry)
    return {"status": "success", "report": entry}

@app.post("/api/health-reports/batch")
def submit_batch_health_reports(batch: BatchHealthReportInput):
    """Offline sync batch endpoint for ASHA mobile apps reconnecting after internet loss."""
    synced_reports = []
    for r in batch.reports:
        res = submit_health_report(r)
        synced_reports.append(res["report"])
    return {
        "status": "success",
        "message": f"Successfully synchronized {len(synced_reports)} offline reports.",
        "synced_count": len(synced_reports),
        "synced_reports": synced_reports
    }

@app.get("/api/water-quality")
def get_water_quality_logs():
    return db.water_quality_logs

@app.post("/api/water-quality")
def log_water_quality(data: WaterQualityInput):
    wqi_calc = ml_engine.calculate_wqi(
        turbidity=data.turbidity_ntu,
        ph=data.ph,
        tds=data.tds_ppm,
        coliform=data.coliform_cfu,
        free_chlorine=data.free_chlorine_ppm or 0.0,
        dissolved_oxygen=data.dissolved_oxygen_mg_l or 5.5
    )
    
    # Find water source name
    source_name = "Unknown Source"
    for ws in db.water_sources:
        if ws["id"] == data.water_source_id:
            source_name = ws["name"]
            break

    entry = {
        "id": f"wql-{str(uuid.uuid4())[:8]}",
        "water_source_id": data.water_source_id,
        "source_name": source_name,
        "recorded_at": datetime.now().isoformat(),
        "method": data.method,
        "turbidity_ntu": data.turbidity_ntu,
        "ph": data.ph,
        "tds_ppm": data.tds_ppm,
        "coliform_cfu": data.coliform_cfu,
        "free_chlorine_ppm": data.free_chlorine_ppm,
        "dissolved_oxygen_mg_l": data.dissolved_oxygen_mg_l,
        "wqi_score": wqi_calc["wqi_score"],
        "grade": wqi_calc["grade"],
        "status": wqi_calc["status"],
        "action": wqi_calc["action"]
    }
    db.water_quality_logs.insert(0, entry)
    
    # Auto-evaluate source health & create alerts if critical
    auto_evaluate_source_risk(
        source_id=data.water_source_id,
        wqi_score=wqi_calc["wqi_score"],
        coliform=data.coliform_cfu,
        turbidity=data.turbidity_ntu
    )

    return {"status": "success", "log": entry, "analysis": wqi_calc}

@app.post("/api/predict/outbreak")
def predict_outbreak(data: OutbreakPredictionInput):
    prediction = ml_engine.predict_outbreak(data.model_dump())
    return prediction

@app.post("/api/predict/wqi")
def predict_wqi(data: WQIPredictionInput):
    wqi_res = ml_engine.calculate_wqi(
        turbidity=data.turbidity,
        ph=data.ph,
        tds=data.tds,
        coliform=data.coliform,
        free_chlorine=data.free_chlorine or 0.2,
        dissolved_oxygen=data.dissolved_oxygen or 6.0
    )
    return wqi_res

@app.get("/api/hotspots")
def get_spatial_hotspots():
    """Returns geospatial outbreak clusters and map annotations."""
    hotspots = []
    for district in db.districts:
        d_name = district["district"]
        # Find matching reports and sources
        d_reports = [r for r in db.health_reports if r["district"] == d_name]
        d_sources = [w for w in db.water_sources if w["district"] == d_name]
        
        severe_count = len([r for r in d_reports if r.get("severity") in ["Severe", "Critical"]])
        bad_sources = len([w for w in d_sources if w.get("status") in ["Critical", "Contaminated", "Warning"]])
        
        if severe_count >= 2 or bad_sources >= 1:
            risk_cat = "CRITICAL" if severe_count >= 2 or any(w.get("status") == "Critical" for w in d_sources) else "HIGH"
            hotspots.append({
                "district": d_name,
                "state": district["state"],
                "lat": district["lat"],
                "lng": district["lng"],
                "risk_category": risk_cat,
                "active_cases": len(d_reports),
                "severe_cases": severe_count,
                "monitored_sources": len(d_sources),
                "contaminated_sources": bad_sources,
                "monsoon_risk_index": district["monsoon_risk_index"],
                "primary_disease_threat": d_reports[0]["suspected_condition"] if d_reports else "Acute Diarrhea"
            })
            
    return {
        "hotspots": hotspots,
        "water_sources": db.water_sources,
        "health_facilities": db.health_facilities
    }

@app.get("/api/alerts")
def get_alerts():
    return db.alerts

@app.post("/api/alerts/broadcast")
def broadcast_alert(broadcast: AlertBroadcastInput):
    alert_obj = None
    for a in db.alerts:
        if a["id"] == broadcast.alert_id:
            alert_obj = a
            a["sms_dispatched"] = True
            break
            
    if not alert_obj:
        raise HTTPException(status_code=404, detail="Alert not found")
        
    broadcast_log = {
        "broadcast_id": f"BC-{str(uuid.uuid4())[:6]}",
        "alert_id": broadcast.alert_id,
        "channel": broadcast.channel,
        "target_role": broadcast.target_role,
        "sent_at": datetime.now().isoformat(),
        "recipient_count": 84,  # e.g., 84 ASHA workers + 4 MOs in district
        "advisory_text": broadcast.custom_advisory or f"[EMERGENCY HEALTH ALERT - OUTBREAKZERO] {alert_obj['title']}. Location: {alert_obj['location']}. Immediate Action: {alert_obj['action_required']}",
        "delivery_status": "Delivered to 84 SIMs across NER Telecom Circles"
    }
    db.sms_broadcast_history.insert(0, broadcast_log)
    return {"status": "success", "broadcast": broadcast_log}

@app.get("/api/resources")
def get_resource_inventory():
    return db.resource_inventory

@app.post("/api/resources/deploy")
def deploy_resources(deploy: ResourceDeployInput):
    stock = db.resource_inventory["stock"]
    stock["ors_sachets"] = max(0, stock["ors_sachets"] - deploy.ors_sachets)
    stock["chlorine_halogen_tablets_100s"] = max(0, stock["chlorine_halogen_tablets_100s"] - deploy.chlorine_tablets)
    stock["iv_ringer_lactate_500ml"] = max(0, stock["iv_ringer_lactate_500ml"] - deploy.iv_fluids)
    stock["rapid_water_testing_kits"] = max(0, stock["rapid_water_testing_kits"] - deploy.testing_kits)
    
    district_key = deploy.district_name.lower().replace(" ", "_").replace("(", "").replace(")", "")
    if district_key not in db.resource_inventory["deployed"]:
        db.resource_inventory["deployed"][district_key] = {"ors": 0, "chlorine_tablets": 0, "iv_fluids": 0, "testing_kits": 0}
        
    d_dep = db.resource_inventory["deployed"][district_key]
    d_dep["ors"] += deploy.ors_sachets
    d_dep["chlorine_tablets"] += deploy.chlorine_tablets
    d_dep["iv_fluids"] += deploy.iv_fluids
    d_dep["testing_kits"] += deploy.testing_kits
    if deploy.mobile_van > 0:
        d_dep["mobile_van"] = d_dep.get("mobile_van", 0) + deploy.mobile_van
        
    return {
        "status": "success",
        "message": f"Successfully dispatched supplies to {deploy.district_name}",
        "current_stock": stock,
        "deployed_district": d_dep
    }

@app.get("/api/sensors")
def get_iot_sensors():
    return db.iot_sensors

@app.post("/api/sensors/simulate-pulse")
def simulate_sensor_pulse(sensor_id: str, surge_contamination: bool = False):
    """Simulates real-time sensor fluctuation or contamination surge."""
    target_sensor = None
    for s in db.iot_sensors:
        if s["sensor_id"] == sensor_id:
            target_sensor = s
            break
            
    if not target_sensor:
        raise HTTPException(status_code=404, detail="Sensor not found")
        
    if surge_contamination:
        target_sensor["turbidity_ntu"] = round(target_sensor["turbidity_ntu"] + 25.0, 1)
        target_sensor["ph"] = round(max(5.2, target_sensor["ph"] - 0.9), 1)
        target_sensor["tds_ppm"] = int(target_sensor["tds_ppm"] + 150)
    else:
        import random
        target_sensor["turbidity_ntu"] = round(max(0.5, target_sensor["turbidity_ntu"] + random.uniform(-1.5, 1.5)), 1)
        target_sensor["ph"] = round(min(8.5, max(6.0, target_sensor["ph"] + random.uniform(-0.1, 0.1))), 2)
        
    target_sensor["last_pulse"] = datetime.now().isoformat()
    
    # Re-evaluate WQI for connected water source
    for ws in db.water_sources:
        if ws["id"] == target_sensor["water_source_id"]:
            coliform = 95.0 if surge_contamination else ws.get("latest_coliform", 10.0)
            auto_evaluate_source_risk(
                source_id=ws["id"],
                wqi_score=112.0 if surge_contamination else ws.get("latest_wqi", 30.0),
                coliform=coliform,
                turbidity=target_sensor["turbidity_ntu"]
            )
            break
            
    return {"status": "success", "sensor": target_sensor}

@app.get("/api/educational-modules")
def get_educational_modules():
    return db.education_modules

# Serve static frontend files
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
