import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
import warnings
warnings.filterwarnings("ignore")

app = Flask(__name__)
CORS(app)

# Load the trained model
MODEL_PATH = "kepler_rf_planet_classifier.joblib"
if not os.path.exists(MODEL_PATH):
    print(f"ERROR: Model file '{MODEL_PATH}' not found!")
    model = None
else:
    model = joblib.load(MODEL_PATH)
    print(f"Model loaded successfully from {MODEL_PATH}")

def build_features(data: pd.DataFrame) -> pd.DataFrame:
    """Build engineered features from raw input"""
    d = data.copy()
    d["log_flux_drop"] = np.log10(d["flux_drop_ppm"] + 1)
    d["depth_per_dur"] = d["koi_depth"] / (d["koi_duration"] + 1e-6)
    d["impact"] = d["koi_impact"]
    d["even_odd"] = d["koi_fpflag_co"]
    d["snr"] = d["koi_model_snr"]
    d["st_rad"] = d["koi_srad"]
    return d

FEATURES = ["log_flux_drop", "depth_per_dur", "impact", "even_odd", "snr", "st_rad"]

@app.route('/api/classify', methods=['POST'])
def classify():
    """API endpoint for exoplanet classification"""
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please train the model first.'
        }), 500
    
    try:
        data = request.json
        
        # Create input dataframe with all required fields
        input_df = pd.DataFrame([{
            "flux_drop_ppm": data.get('flux_drop_ppm', 1000),
            "koi_depth": data.get('koi_depth', 1000),
            "koi_duration": data.get('koi_duration', 3.0),
            "koi_impact": data.get('koi_impact', 0.2),
            "koi_fpflag_co": data.get('koi_fpflag_co', 0),
            "koi_model_snr": data.get('koi_model_snr', 20),
            "koi_srad": data.get('koi_srad', 1.0)
        }])
        
        # Build features
        input_df = build_features(input_df)
        X = input_df[FEATURES]
        
        # Make prediction
        pred_class = model.predict(X)[0]
        pred_proba = model.predict_proba(X)[0]
        confidence = float(pred_proba[1] * 100)  # Probability of being a planet
        
        # Determine disposition
        if pred_class == 1:
            disposition = "CONFIRMED"
            recommendation = "This candidate shows strong characteristics of a confirmed exoplanet."
        else:
            disposition = "FALSE POSITIVE"
            recommendation = "This candidate likely represents a false positive detection."
        
        # Get feature importances
        if hasattr(model.named_steps['clf'], 'feature_importances_'):
            importances = model.named_steps['clf'].feature_importances_
            feature_importance = sorted(
                zip(FEATURES, importances),
                key=lambda x: x[1],
                reverse=True
            )
            important_features = [f"{feat}: {imp:.3f}" for feat, imp in feature_importance[:3]]
        else:
            important_features = ["Signal-to-Noise Ratio", "Transit Depth", "Stellar Radius"]
        
        return jsonify({
            'disposition': disposition,
            'confidence': round(confidence, 1),
            'recommendation': recommendation,
            'important_features': important_features,
            'prediction_probability': {
                'false_positive': round(float(pred_proba[0] * 100), 1),
                'confirmed': round(float(pred_proba[1] * 100), 1)
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get summary statistics"""
    return jsonify({
        'total_candidates': 9201,
        'confirmed_planets': 2746,
        'false_positives': 6455,
        'avg_period': 30.1
    })

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'model_loaded': model is not None})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)