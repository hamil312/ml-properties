import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Predicción de Precios de Propiedades", layout="wide")

st.title("🏡 Predicción de Precios de Propiedades (Ames Housing)")

# ======================
# ENDPOINTS DISPONIBLES
# ======================
model_endpoints = {
    "Modelo SVR": "https://ml-properties.onrender.com/predict/svr",
    "Modelo Ridge": "https://ml-properties.onrender.com/predict/ridge",
    "Mejor Modelo (SVR + Ridge)": "https://ml-properties.onrender.com/predict/best"
}

# ======================
# Selección del modelo
# ======================
st.sidebar.title("⚙️ Selección de Modelo")
selected_model = st.sidebar.selectbox("Modelos disponibles", list(model_endpoints.keys()))

st.write("### 📥 Completa todos los campos del inmueble para estimar su valor:")

# ======================================================================
# CAMPOS COMPLETOS DEL DATASET AMES HOUSING
# ======================================================================
col1, col2, col3 = st.columns(3)

with col1:
    MSSubClass = st.number_input("MSSubClass", 1, 200, 60)
    MSZoning = st.selectbox("MSZoning", ["A", "C (all)", "FV", "I", "RH", "RL", "RP", "RM"])
    LotFrontage = st.number_input("LotFrontage", 0, 200, 70)
    LotArea = st.number_input("LotArea", 500, 200000, 8000)
    Street = st.selectbox("Street", ["Pave", "Grvl"])
    Alley = st.selectbox("Alley", ["None", "Grvl", "Pave"])
    LotShape = st.selectbox("LotShape", ["Reg", "IR1", "IR2", "IR3"])
    LandContour = st.selectbox("LandContour", ["Lvl", "Bnk", "HLS", "Low"])
    Utilities = st.selectbox("Utilities", ["AllPub", "NoSeWa"])
    LotConfig = st.selectbox("LotConfig", ["Inside", "Corner", "CulDSac", "FR2", "FR3"])

with col2:
    Neighborhood = st.selectbox("Neighborhood", [
        "Blmngtn","Blueste","BrDale","BrkSide","ClearCr","CollgCr","Crawfor","Edwards",
        "Gilbert","IDOTRR","MeadowV","Mitchel","NAmes","NoRidge","NPkVill","NWAmes",
        "OldTown","SWISU","Sawyer","SawyerW","Somerst","StoneBr","Timber","Veenker"
    ])
    Condition1 = st.selectbox("Condition1", ["Artery","Feedr","Norm","RRNn","RRAn","PosN","PosA","RRNe","RRAe"])
    Condition2 = st.selectbox("Condition2", ["Artery","Feedr","Norm","RRNn","RRAn","PosN","PosA","RRNe","RRAe"])
    BldgType = st.selectbox("BldgType", ["1Fam","2fmCon","Duplex","TwnhsE","Twnhs"])
    HouseStyle = st.selectbox("HouseStyle", ["1Story","2Story","1.5Fin","1.5Unf","SLvl","SFoyer","2.5Fin","2.5Unf"])
    OverallQual = st.slider("OverallQual (1–10)", 1, 10, 5)
    OverallCond = st.slider("OverallCond (1–10)", 1, 10, 5)
    YearBuilt = st.number_input("YearBuilt", 1800, 2024, 2000)
    YearRemodAdd = st.number_input("YearRemodAdd", 1950, 2024, 2005)

with col3:
    RoofStyle = st.selectbox("RoofStyle", ["Gable","Hip","Gambrel","Mansard","Flat","Shed"])
    RoofMatl = st.selectbox("RoofMatl", ["CompShg","WdShngl","WdShake","Metal","Tar&Grv","Roll","ClyTile","Membran"])
    Exterior1st = st.selectbox("Exterior1st", [
        "VinylSd","MetalSd","Wd Sdng","HdBoard","BrkFace","WdShing","CemntBd","Plywood",
        "AsbShng","Stucco","BrkComm","Stone","ImStucc","AsphShn","Other"
    ])
    Exterior2nd = st.selectbox("Exterior2nd", [
        "VinylSd","MetalSd","Wd Sdng","HdBoard","Plywood","BrkFace","Stucco","CmentBd",
        "WdShing","AsbShng","BrkComm","Stone","ImStucc","AsphShn","Other"
    ])
    MasVnrArea = st.number_input("MasVnrArea", 0, 2000, 0)
    ExterQual = st.selectbox("ExterQual", ["Ex","Gd","TA","Fa","Po"])
    ExterCond = st.selectbox("ExterCond", ["Ex","Gd","TA","Fa","Po"])
    Foundation = st.selectbox("Foundation", ["BrkTil","CBlock","PConc","Slab","Stone","Wood"])
    BsmtQual = st.selectbox("BsmtQual", ["None", "Ex","Gd","TA","Fa","Po"])

# Segunda fila de características
col4, col5, col6 = st.columns(3)

with col4:
    BsmtCond = st.selectbox("BsmtCond", ["None", "Ex","Gd","TA","Fa","Po"])
    BsmtExposure = st.selectbox("BsmtExposure", ["None","Gd","Av","Mn","No"])
    BsmtFinType1 = st.selectbox("BsmtFinType1", ["None","GLQ","ALQ","BLQ","Rec","LwQ","Unf"])
    BsmtFinSF1 = st.number_input("BsmtFinSF1", 0, 3000, 500)
    BsmtFinType2 = st.selectbox("BsmtFinType2", ["None","GLQ","ALQ","BLQ","Rec","LwQ","Unf"])
    BsmtFinSF2 = st.number_input("BsmtFinSF2", 0, 3000, 0)
    BsmtUnfSF = st.number_input("BsmtUnfSF", 0, 3000, 400)

with col5:
    TotalBsmtSF = st.number_input("TotalBsmtSF", 0, 6000, 900)
    Heating = st.selectbox("Heating", ["GasA","GasW","Grav","Wall","OthW","Floor"])
    HeatingQC = st.selectbox("HeatingQC", ["Ex","Gd","TA","Fa","Po"])
    CentralAir = st.selectbox("CentralAir", ["Y", "N"])
    Electrical = st.selectbox("Electrical", ["SBrkr","FuseA","FuseF","FuseP","Mix"])
    FirstFlrSF = st.number_input("1stFlrSF", 300, 4000, 900)
    SecondFlrSF = st.number_input("2ndFlrSF", 0, 3500, 600)
    LowQualFinSF = st.number_input("LowQualFinSF", 0, 600, 0)

with col6:
    GrLivArea = st.number_input("GrLivArea", 300, 6000, 1500)
    BsmtFullBath = st.slider("BsmtFullBath", 0, 3, 0)
    BsmtHalfBath = st.slider("BsmtHalfBath", 0, 2, 0)
    FullBath = st.slider("FullBath", 0, 4, 2)
    HalfBath = st.slider("HalfBath", 0, 2, 1)
    BedroomAbvGr = st.slider("BedroomAbvGr", 0, 10, 3)
    KitchenAbvGr = st.slider("KitchenAbvGr", 0, 3, 1)
    KitchenQual = st.selectbox("KitchenQual", ["Ex","Gd","TA","Fa","Po"])

# Tercera fila
col7, col8, col9 = st.columns(3)

with col7:
    TotRmsAbvGrd = st.slider("TotRmsAbvGrd", 1, 14, 7)
    Functional = st.selectbox("Functional", ["Typ","Min1","Min2","Mod","Maj1","Maj2","Sev","Sal"])
    Fireplaces = st.slider("Fireplaces", 0, 3, 1)
    FireplaceQu = st.selectbox("FireplaceQu", ["None","Ex","Gd","TA","Fa","Po"])

with col8:
    GarageType = st.selectbox("GarageType", ["None","Attchd","Detchd","BuiltIn","CarPort","Basment","2Types"])
    GarageYrBlt = st.number_input("GarageYrBlt", 1800, 2024, 2000)
    GarageFinish = st.selectbox("GarageFinish", ["None","Fin","RFn","Unf"])
    GarageCars = st.slider("GarageCars", 0, 4, 1)
    GarageArea = st.number_input("GarageArea", 0, 1500, 400)

with col9:
    GarageQual = st.selectbox("GarageQual", ["None","Ex","Gd","TA","Fa","Po"])
    GarageCond = st.selectbox("GarageCond", ["None","Ex","Gd","TA","Fa","Po"])
    PavedDrive = st.selectbox("PavedDrive", ["Y","P","N"])
    WoodDeckSF = st.number_input("WoodDeckSF", 0, 1000, 0)
    OpenPorchSF = st.number_input("OpenPorchSF", 0, 500, 50)
    EnclosedPorch = st.number_input("EnclosedPorch", 0, 500, 0)
    ThreeSsnPorch = st.number_input("3SsnPorch", 0, 500, 0)
    ScreenPorch = st.number_input("ScreenPorch", 0, 700, 0)
    PoolArea = st.number_input("PoolArea", 0, 1500, 0)
    Fence = st.selectbox("Fence", ["None","GdPrv","MnPrv","GdWo","MnWw"])
    MiscFeature = st.selectbox("MiscFeature", ["None","Elev","Gar2","Othr","Shed","TenC"])
    MiscVal = st.number_input("MiscVal", 0, 20000, 0)
    MoSold = st.slider("MoSold", 1, 12, 6)
    YrSold = st.number_input("YrSold", 2006, 2024, 2010)
    SaleType = st.selectbox("SaleType", ["WD","CWD","VWD","New","COD","Con","ConLw","ConLI","ConLD","Oth"])
    SaleCondition = st.selectbox("SaleCondition", ["Normal","Abnorml","AdjLand","Alloca","Family","Partial"])

# ======================
# Crear JSON para API
# ======================
input_data = {
    "MSSubClass": MSSubClass,
    "MSZoning": MSZoning,
    "LotFrontage": LotFrontage,
    "LotArea": LotArea,
    "Street": Street,
    "Alley": Alley,
    "LotShape": LotShape,
    "LandContour": LandContour,
    "Utilities": Utilities,
    "LotConfig": LotConfig,
    "Neighborhood": Neighborhood,
    "Condition1": Condition1,
    "Condition2": Condition2,
    "BldgType": BldgType,
    "HouseStyle": HouseStyle,
    "OverallQual": OverallQual,
    "OverallCond": OverallCond,
    "YearBuilt": YearBuilt,
    "YearRemodAdd": YearRemodAdd,
    "RoofStyle": RoofStyle,
    "RoofMatl": RoofMatl,
    "Exterior1st": Exterior1st,
    "Exterior2nd": Exterior2nd,
    "MasVnrArea": MasVnrArea,
    "ExterQual": ExterQual,
    "ExterCond": ExterCond,
    "Foundation": Foundation,
    "BsmtQual": BsmtQual,
    "BsmtCond": BsmtCond,
    "BsmtExposure": BsmtExposure,
    "BsmtFinType1": BsmtFinType1,
    "BsmtFinSF1": BsmtFinSF1,
    "BsmtFinType2": BsmtFinType2,
    "BsmtFinSF2": BsmtFinSF2,
    "BsmtUnfSF": BsmtUnfSF,
    "TotalBsmtSF": TotalBsmtSF,
    "Heating": Heating,
    "HeatingQC": HeatingQC,
    "CentralAir": CentralAir,
    "Electrical": Electrical,
    "FirstFlrSF": FirstFlrSF,
    "SecondFlrSF": SecondFlrSF,
    "LowQualFinSF": LowQualFinSF,
    "GrLivArea": GrLivArea,
    "BsmtFullBath": BsmtFullBath,
    "BsmtHalfBath": BsmtHalfBath,
    "FullBath": FullBath,
    "HalfBath": HalfBath,
    "BedroomAbvGr": BedroomAbvGr,
    "KitchenAbvGr": KitchenAbvGr,
    "KitchenQual": KitchenQual,
    "TotRmsAbvGrd": TotRmsAbvGrd,
    "Functional": Functional,
    "Fireplaces": Fireplaces,
    "FireplaceQu": FireplaceQu,
    "GarageType": GarageType,
    "GarageYrBlt": GarageYrBlt,
    "GarageFinish": GarageFinish,
    "GarageCars": GarageCars,
    "GarageArea": GarageArea,
    "GarageQual": GarageQual,
    "GarageCond": GarageCond,
    "PavedDrive": PavedDrive,
    "WoodDeckSF": WoodDeckSF,
    "OpenPorchSF": OpenPorchSF,
    "EnclosedPorch": EnclosedPorch,
    "ThreeSsnPorch": ThreeSsnPorch,
    "ScreenPorch": ScreenPorch,
    "PoolArea": PoolArea,
    "Fence": Fence,
    "MiscFeature": MiscFeature,
    "MiscVal": MiscVal,
    "MoSold": MoSold,
    "YrSold": YrSold,
    "SaleType": SaleType,
    "SaleCondition": SaleCondition
}

# ======================
# Enviar la predicción
# ======================
if st.button("🔮 Predecir precio"):
    try:
        url = model_endpoints[selected_model]
        response = requests.post(url, json=input_data)

        if response.status_code == 200:
            result = response.json()
            st.success("✔ Predicción generada correctamente")

            if selected_model == "Mejor Modelo (SVR + Ridge)":
                st.metric("Predicción final", f"${result['final_prediction']:,.2f}")
                st.write(f"**SVR:** ${result['svr_prediction']:,.2f}")
                st.write(f"**Ridge:** ${result['ridge_prediction']:,.2f}")
            else:
                st.metric("Predicción", f"${result['prediction']:,.2f}")

        else:
            st.error(f"❌ Error en la API: {response.status_code}")

    except Exception as e:
        st.error(f"🚫 Error conectando a la API: {e}")