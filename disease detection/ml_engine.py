"""
JalSuraksha NER - Machine Learning & Epidemiological Anomaly Engine
Handles Outbreak Risk Prediction, Water Quality Index (WQI) Computation,
Bacterial Contamination Risk Modeling, and Geospatial Disease Hotspot Detection.
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Any, Tuple
import math

class JalSurakshaMLEngine:
    def __init__(self):
        self.risk_classifier = None
        self.disease_classifier = None
        self.scaler = StandardScaler()
        self.is_trained = False
        self._initialize_and_train_models()

    def _generate_synthetic_ner_training_data(self, n_samples: int = 600) -> pd.DataFrame:
        """
        Generates a realistic epidemiological & environmental dataset modeled after
        Northeast India conditions (monsoon patterns, flash floods, hilly tea gardens,
        bamboo water sources, and seasonal diarrheal surges).
        """
        np.random.seed(42)
        
        # Environmental and clinical features
        symptom_count_7d = np.random.poisson(lam=12, size=n_samples)
        water_turbidity_ntu = np.random.exponential(scale=18, size=n_samples)
        water_ph = np.random.normal(loc=7.1, scale=0.8, size=n_samples)
        water_coliform_cfu = np.random.exponential(scale=45, size=n_samples)
        water_tds_ppm = np.random.normal(loc=280, scale=120, size=n_samples)
        water_free_chlorine_ppm = np.random.exponential(scale=0.15, size=n_samples)
        rainfall_7d_mm = np.random.gamma(shape=2.5, scale=40, size=n_samples) # Heavy NER monsoon
        flood_risk_index = np.clip(rainfall_7d_mm / 250.0 + np.random.normal(0, 0.1, n_samples), 0.0, 1.0)
        temperature_c = np.random.normal(loc=27, scale=4, size=n_samples)
        sanitation_coverage_pct = np.random.uniform(35, 90, size=n_samples)
        
        # Clinical symptoms breakdown
        fever_ratio = np.random.uniform(0.1, 0.9, size=n_samples)
        vomiting_ratio = np.random.uniform(0.1, 0.8, size=n_samples)
        jaundice_ratio = np.random.uniform(0.0, 0.6, size=n_samples)
        
        df = pd.DataFrame({
            "symptom_count_7d": symptom_count_7d,
            "water_turbidity_ntu": np.clip(water_turbidity_ntu, 0.1, 150.0),
            "water_ph": np.clip(water_ph, 4.5, 9.5),
            "water_coliform_cfu": np.clip(water_coliform_cfu, 0.0, 500.0),
            "water_tds_ppm": np.clip(water_tds_ppm, 30.0, 1200.0),
            "water_free_chlorine_ppm": np.clip(water_free_chlorine_ppm, 0.0, 2.0),
            "rainfall_7d_mm": np.clip(rainfall_7d_mm, 0.0, 450.0),
            "flood_risk_index": flood_risk_index,
            "temperature_c": np.clip(temperature_c, 12.0, 40.0),
            "sanitation_coverage_pct": sanitation_coverage_pct,
            "fever_ratio": fever_ratio,
            "vomiting_ratio": vomiting_ratio,
            "jaundice_ratio": jaundice_ratio,
        })
        
        # Outbreak risk scoring logic based on epidemiological rules
        risk_score = (
            (df["symptom_count_7d"] * 2.5) +
            (df["water_turbidity_ntu"] * 0.8) +
            (df["water_coliform_cfu"] * 0.6) +
            (df["flood_risk_index"] * 35.0) +
            (df["rainfall_7d_mm"] * 0.15) +
            (np.where(df["water_free_chlorine_ppm"] < 0.2, 20.0, 0.0)) +
            (np.where((df["water_ph"] < 6.5) | (df["water_ph"] > 8.5), 15.0, 0.0)) +
            ((100.0 - df["sanitation_coverage_pct"]) * 0.4)
        )
        
        # Risk level classification
        conditions = [
            risk_score < 60,
            (risk_score >= 60) & (risk_score < 110),
            (risk_score >= 110) & (risk_score < 170),
            risk_score >= 170
        ]
        choices = [0, 1, 2, 3]
        df["risk_level"] = np.select(conditions, choices, default=1)
        
        # Primary suspected disease heuristic
        disease_labels = []
        for _, row in df.iterrows():
            if row["jaundice_ratio"] > 0.35 and row["water_coliform_cfu"] > 25:
                disease_labels.append("Hepatitis A / E")
            elif row["vomiting_ratio"] > 0.55 and row["water_coliform_cfu"] > 50 and row["symptom_count_7d"] > 20:
                disease_labels.append("Cholera (Vibrio cholerae)")
            elif row["fever_ratio"] > 0.55 and row["symptom_count_7d"] > 10:
                disease_labels.append("Typhoid (Salmonella enterica)")
            else:
                disease_labels.append("Acute Diarrheal Disease (ADD)")
                
        df["suspected_disease"] = disease_labels
        return df

    def _initialize_and_train_models(self):
        """Train the Random Forest / Gradient Boosting models."""
        df = self._generate_synthetic_ner_training_data()
        
        feature_cols = [
            "symptom_count_7d", "water_turbidity_ntu", "water_ph", "water_coliform_cfu",
            "water_tds_ppm", "water_free_chlorine_ppm", "rainfall_7d_mm", "flood_risk_index",
            "temperature_c", "sanitation_coverage_pct", "fever_ratio", "vomiting_ratio", "jaundice_ratio"
        ]
        
        X = df[feature_cols]
        y_risk = df["risk_level"]
        y_disease = df["suspected_disease"]
        
        self.scaler.fit(X)
        X_scaled = self.scaler.transform(X)
        
        # Risk classifier
        self.risk_classifier = RandomForestClassifier(
            n_estimators=30,
            max_depth=5,
            random_state=42
        )
        self.risk_classifier.fit(X_scaled, y_risk)
        
        # Disease classifier
        self.disease_classifier = RandomForestClassifier(
            n_estimators=30,
            max_depth=5,
            random_state=42
        )
        self.disease_classifier.fit(X_scaled, y_disease)
        
        self.feature_cols = feature_cols
        self.is_trained = True

    def calculate_wqi(self, turbidity: float, ph: float, tds: float, coliform: float, free_chlorine: float = 0.2, dissolved_oxygen: float = 6.0) -> Dict[str, Any]:
        """
        Calculates Water Quality Index (WQI) based on Indian Standards (BIS 10500:2012) & WHO guidelines.
        Returns WQI score, quality rating, and safety advice.
        """
        # Unit weight factors (sum to 1.0)
        weights = {
            "ph": 0.20,
            "turbidity": 0.20,
            "tds": 0.15,
            "coliform": 0.25,
            "chlorine": 0.10,
            "do": 0.10
        }
        
        # Quality sub-indices (q_i) calculation: 100 is ideal, >100 is bad
        # 1. pH (Ideal: 7.0, Permissible: 6.5 - 8.5)
        if 6.5 <= ph <= 8.5:
            q_ph = abs(ph - 7.0) / (8.5 - 7.0) * 50
        else:
            q_ph = 100 + abs(ph - 7.0) * 40
            
        # 2. Turbidity (Standard: 1.0 NTU, Permissible: 5.0 NTU)
        q_turbidity = (turbidity / 5.0) * 50 if turbidity <= 5.0 else 50 + (turbidity - 5.0) * 2.5
        
        # 3. TDS (Standard: 500 ppm, Permissible: 2000 ppm)
        q_tds = (tds / 500.0) * 50 if tds <= 500.0 else 50 + ((tds - 500.0) / 1500.0) * 50
        
        # 4. Coliform (Standard: 0 CFU/100ml, Permissible: 10 CFU/100ml)
        q_coliform = 0 if coliform <= 0 else (coliform / 10.0) * 50 if coliform <= 10 else 50 + coliform * 1.5
        
        # 5. Free Chlorine (Standard: 0.5 ppm, Minimum: 0.2 ppm)
        q_chlorine = 20 if free_chlorine >= 0.2 else 80 + (0.2 - max(free_chlorine, 0)) * 200
        
        # 6. Dissolved Oxygen (Standard: 6.0 mg/L)
        q_do = (6.0 / max(dissolved_oxygen, 0.1)) * 30
        
        # Weighted overall WQI
        wqi = (
            weights["ph"] * q_ph +
            weights["turbidity"] * q_turbidity +
            weights["tds"] * q_tds +
            weights["coliform"] * q_coliform +
            weights["chlorine"] * q_chlorine +
            weights["do"] * q_do
        )
        
        wqi = round(float(wqi), 1)
        
        # Classification
        if wqi <= 35:
            status = "Excellent (Safe for Drinking)"
            grade = "A"
            color = "#10b981" # Emerald green
            action = "Water is safe. Regular periodic testing recommended."
            is_potable = True
        elif wqi <= 60:
            status = "Good (Mild Treatment Recommended)"
            grade = "B"
            color = "#3b82f6" # Blue
            action = "Boil or filter before domestic drinking."
            is_potable = True
        elif wqi <= 85:
            status = "Poor (Contamination Warning)"
            grade = "C"
            color = "#f59e0b" # Amber
            action = "Requires mandatory boiling (min 3 mins) and chlorine tablet disinfection."
            is_potable = False
        elif wqi <= 120:
            status = "Very Poor (High Pathogen Risk)"
            grade = "D"
            color = "#f97316" # Orange
            action = "Unsafe for consumption. Seal source and initiate shock chlorination."
            is_potable = False
        else:
            status = "Critical (Biohazard / Severe Contamination)"
            grade = "E"
            color = "#ef4444" # Red
            action = "IMMEDIATE CLOSURE. Alternative tanker water supply must be mobilized."
            is_potable = False

        return {
            "wqi_score": wqi,
            "status": status,
            "grade": grade,
            "color": color,
            "action": action,
            "is_potable": is_potable,
            "sub_indices": {
                "ph_index": round(q_ph, 1),
                "turbidity_index": round(q_turbidity, 1),
                "coliform_index": round(q_coliform, 1),
                "tds_index": round(q_tds, 1),
                "chlorine_index": round(q_chlorine, 1)
            }
        }

    def predict_outbreak(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Runs the full AI Outbreak Risk evaluation.
        Inputs: symptom counts, water metrics, rainfall, flood index, clinical ratios.
        """
        features = [
            float(input_data.get("symptom_count_7d", 10)),
            float(input_data.get("water_turbidity_ntu", 15.0)),
            float(input_data.get("water_ph", 7.2)),
            float(input_data.get("water_coliform_cfu", 30.0)),
            float(input_data.get("water_tds_ppm", 300.0)),
            float(input_data.get("water_free_chlorine_ppm", 0.05)),
            float(input_data.get("rainfall_7d_mm", 80.0)),
            float(input_data.get("flood_risk_index", 0.3)),
            float(input_data.get("temperature_c", 28.0)),
            float(input_data.get("sanitation_coverage_pct", 60.0)),
            float(input_data.get("fever_ratio", 0.4)),
            float(input_data.get("vomiting_ratio", 0.3)),
            float(input_data.get("jaundice_ratio", 0.05))
        ]
        
        X_in = pd.DataFrame([features], columns=self.feature_cols)
        X_scaled = self.scaler.transform(X_in)
        
        # Predict risk level
        risk_level = int(self.risk_classifier.predict(X_scaled)[0])
        risk_probs = self.risk_classifier.predict_proba(X_scaled)[0]
        
        # Predict suspected disease
        suspected_disease = str(self.disease_classifier.predict(X_scaled)[0])
        disease_probs = self.disease_classifier.predict_proba(X_scaled)[0]
        disease_classes = self.disease_classifier.classes_
        
        disease_prob_map = {cls: round(float(prob), 3) for cls, prob in zip(disease_classes, disease_probs)}
        
        risk_levels_meta = [
            {"level": 0, "name": "Safe / Low Risk", "badge": "SAFE", "color": "#10b981"},
            {"level": 1, "name": "Moderate / Advisory", "badge": "MODERATE", "color": "#f59e0b"},
            {"level": 2, "name": "High Risk / Warning", "badge": "HIGH RISK", "color": "#f97316"},
            {"level": 3, "name": "Critical Outbreak", "badge": "CRITICAL EPIDEMIC", "color": "#ef4444"}
        ]
        
        # Calculate Estimated Transmission Multiplier (R0 proxy)
        symptom_c = features[0]
        coliform = features[3]
        flood = features[7]
        r0_proxy = round(max(0.6, 0.8 + (risk_level * 0.65) + (coliform / 100.0 * 0.4) + (flood * 0.5)), 2)
        
        # Calculate resource recommendation package
        affected_pop_est = int(max(15, symptom_c * (4.5 if risk_level >= 2 else 2.2)))
        households = int(math.ceil(affected_pop_est / 4.5))
        
        resource_recommendations = {
            "ors_sachets_needed": int(affected_pop_est * 4),
            "chlorine_halogen_tablets": int(households * 60),
            "iv_ringer_lactate_bottles": int(affected_pop_est * 1.5 if "Cholera" in suspected_disease or risk_level == 3 else affected_pop_est * 0.3),
            "mobile_health_teams": max(1, math.ceil(affected_pop_est / 80)),
            "water_testing_kits_needed": max(5, math.ceil(households / 15)),
            "emergency_tanker_supply_liters": int(households * 45 * 7) if risk_level >= 2 else 0
        }
        
        wqi_result = self.calculate_wqi(
            turbidity=features[1],
            ph=features[2],
            tds=features[4],
            coliform=features[3],
            free_chlorine=features[5]
        )
        
        return {
            "risk_level": risk_level,
            "risk_meta": risk_levels_meta[risk_level],
            "outbreak_probability": round(float(sum(risk_probs[2:]) if len(risk_probs) > 2 else risk_probs[-1]), 3),
            "risk_probabilities": {
                "low": round(float(risk_probs[0]), 3) if len(risk_probs) > 0 else 0.0,
                "moderate": round(float(risk_probs[1]), 3) if len(risk_probs) > 1 else 0.0,
                "high": round(float(risk_probs[2]), 3) if len(risk_probs) > 2 else 0.0,
                "critical": round(float(risk_probs[3]), 3) if len(risk_probs) > 3 else 0.0,
            },
            "suspected_primary_disease": suspected_disease,
            "disease_probability_distribution": disease_prob_map,
            "r0_transmission_index": r0_proxy,
            "estimated_affected_population": affected_pop_est,
            "water_quality_analysis": wqi_result,
            "resource_recommendations": resource_recommendations
        }

# Global singleton
ml_engine = JalSurakshaMLEngine()
