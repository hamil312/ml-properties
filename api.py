from flask import Flask, request, jsonify
import joblib
import pandas as pd
import json

app = Flask(__name__)

# Cargar modelos
svr_model = joblib.load("propertySVR_model.pkl")
ridge_model = joblib.load("propertyLR_model.pkl")

# Cargar features de cada modelo
ridge_features = json.load(open("features.json"))
svr_features = json.load(open("svr_features.json"))

@app.route("/predict/ridge", methods=["POST"])
def predict_ridge():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])

        # Ajustar columnas
        df_ridge = df.copy()
        missing_cols = set(ridge_features) - set(df_ridge.columns)
        for col in missing_cols:
            df_ridge[col] = 0

        df_ridge = df_ridge[ridge_features]

        pred = ridge_model.predict(df_ridge)[0]
        return jsonify({"prediction": float(pred)})

    except Exception as e:
        print("ERROR en /predict/ridge:", e)
        return jsonify({"error": str(e)}), 400


@app.route("/predict/svr", methods=["POST"])
def predict_svr():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])

        df_svr = df.copy()

        missing_cols = set(svr_features) - set(df_svr.columns)
        for col in missing_cols:
            df_svr[col] = None  # Para OneHotEncoder

        df_svr = df_svr[svr_features]

        pred = svr_model.predict(df_svr)[0]

        return jsonify({"prediction": float(pred)})

    except Exception as e:
        print("ERROR en /predict/svr:", e)
        return jsonify({"error": str(e)}), 400


@app.route("/predict/best", methods=["POST"])
def predict_best():
    try:
        data = request.get_json()
        df = pd.DataFrame([data])

        # ---- Ridge alignment ----
        df_ridge = df.copy()
        missing_cols_ridge = set(ridge_features) - set(df_ridge.columns)
        for col in missing_cols_ridge:
            df_ridge[col] = 0
        df_ridge = df_ridge[ridge_features]
        pred_ridge = ridge_model.predict(df_ridge)[0]

        # ---- SVR alignment (igual que en /predict/svr) ----
        df_svr = df.copy()

        # Agregar columnas faltantes como None (para OneHotEncoder)
        missing_cols_svr = set(svr_features) - set(df_svr.columns)
        for col in missing_cols_svr:
            df_svr[col] = None

        # Ordenar exactamente como fue entrenado
        df_svr = df_svr[svr_features]

        pred_svr = svr_model.predict(df_svr)[0]

        # ---- Promedio ----
        final_pred = (pred_svr + pred_ridge) / 2

        return jsonify({
            "svr_prediction": float(pred_svr),
            "ridge_prediction": float(pred_ridge),
            "final_prediction": float(final_pred)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)