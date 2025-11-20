# API para el uso de modelos de predicción de precios de propiedades
Esta API ofrece predicciones del precio de propiedades del dataset House Prices – Kaggle, usando dos modelos entrenados:

*Ridge Regression*

*Support Vector Regression (SVR)*

*Modelo combinado (promedio SVR + Ridge)*

La api esta disponible en https://ml-properties.onrender.com y sus endpoints son:
* *Modelo SVR*: https://ml-properties.onrender.com/predict/svr
* *Modelo Ridge*: https://ml-properties.onrender.com/predict/ridge,
* *Mejor Modelo (SVR + Ridge)*: https://ml-properties.onrender.com/predict/best

Para uso fácil se puede correr app.py del repositorio, solo es necesario descargar el repositorio y correr streamlit run app.py, esta app ya utiliza estos endpoints y es la forma más sencilla y visual de acceder a ellos
Sin embargo, si desea utilizarla sin interfaz gráfica es posible a través de los siguientes ejemplos:

## Ridge:
### For apps like Postman
POST https://ml-properties.onrender.com/predict/ridge

{
  "MSSubClass": 20,
  "MSZoning": "RL",
  "LotFrontage": 70,
  "LotArea": 8000,
  "Street": "Pave",
  "Neighborhood": "CollgCr",
  "OverallQual": 6,
  "OverallCond": 5,
  "YearBuilt": 2005,
  "YearRemodAdd": 2006,
  "GrLivArea": 1500,
  "FullBath": 2,
  "BedroomAbvGr": 3,
  "KitchenQual": "Gd",
  "TotRmsAbvGrd": 7,
  "GarageCars": 2,
  "GarageArea": 400,
  "SaleType": "WD",
  "SaleCondition": "Normal"
}

### curl
curl -X POST "https://ml-properties.onrender.com/predict/ridge" \
     -H "Content-Type: application/json" \
     -d '{
           "MSSubClass": 20,
           "MSZoning": "RL",
           "LotFrontage": 70,
           "LotArea": 8000,
           "Street": "Pave",
           "Neighborhood": "CollgCr",
           "OverallQual": 6,
           "OverallCond": 5,
           "YearBuilt": 2005,
           "YearRemodAdd": 2006,
           "GrLivArea": 1500,
           "FullBath": 2,
           "BedroomAbvGr": 3,
           "KitchenQual": "Gd",
           "TotRmsAbvGrd": 7,
           "GarageCars": 2,
           "GarageArea": 400,
           "SaleType": "WD",
           "SaleCondition": "Normal"
         }'

## SVR:
### For apps like Postman
POST https://ml-properties.onrender.com/predict/svr

{
  "MSSubClass": 20,
  "MSZoning": "RL",
  "LotFrontage": 70,
  "LotArea": 8000,
  "Street": "Pave",
  "Neighborhood": "CollgCr",
  "OverallQual": 6,
  "OverallCond": 5,
  "YearBuilt": 2005,
  "YearRemodAdd": 2006,
  "GrLivArea": 1500,
  "FullBath": 2,
  "BedroomAbvGr": 3,
  "KitchenQual": "Gd",
  "TotRmsAbvGrd": 7,
  "GarageCars": 2,
  "GarageArea": 400,
  "SaleType": "WD",
  "SaleCondition": "Normal"
}

### CURL
curl -X POST "https://ml-properties.onrender.com/predict/svr" \
     -H "Content-Type: application/json" \
     -d '{
      "MSSubClass": 20,
      "MSZoning": "RL",
      "LotFrontage": 70,
      "LotArea": 8000,
      "Street": "Pave",
      "Neighborhood": "CollgCr",
      "OverallQual": 6,
      "OverallCond": 5,
      "YearBuilt": 2005,
      "YearRemodAdd": 2006,
      "GrLivArea": 1500,
      "FullBath": 2,
      "BedroomAbvGr": 3,
      "KitchenQual": "Gd",
      "TotRmsAbvGrd": 7,
      "GarageCars": 2,
      "GarageArea": 400,
      "SaleType": "WD",
      "SaleCondition": "Normal"
    }'

## Both:
### For apps like Postman
POST https://ml-properties.onrender.com/predict/best

{
  "MSSubClass": 20,
  "MSZoning": "RL",
  "LotFrontage": 70,
  "LotArea": 8000,
  "Street": "Pave",
  "Neighborhood": "CollgCr",
  "OverallQual": 6,
  "OverallCond": 5,
  "YearBuilt": 2005,
  "YearRemodAdd": 2006,
  "GrLivArea": 1500,
  "FullBath": 2,
  "BedroomAbvGr": 3,
  "KitchenQual": "Gd",
  "TotRmsAbvGrd": 7,
  "GarageCars": 2,
  "GarageArea": 400,
  "SaleType": "WD",
  "SaleCondition": "Normal"
}

### CURL
curl -X POST "https://ml-properties.onrender.com/predict/best" \
     -H "Content-Type: application/json" \
     -d '{
      "MSSubClass": 20,
      "MSZoning": "RL",
      "LotFrontage": 70,
      "LotArea": 8000,
      "Street": "Pave",
      "Neighborhood": "CollgCr",
      "OverallQual": 6,
      "OverallCond": 5,
      "YearBuilt": 2005,
      "YearRemodAdd": 2006,
      "GrLivArea": 1500,
      "FullBath": 2,
      "BedroomAbvGr": 3,
      "KitchenQual": "Gd",
      "TotRmsAbvGrd": 7,
      "GarageCars": 2,
      "GarageArea": 400,
      "SaleType": "WD",
      "SaleCondition": "Normal"
    }'
