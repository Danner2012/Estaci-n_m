import joblib
import pandas as pd

# Cargar modelo entrenado
model = joblib.load("modelo_lluvia.pkl")

print("=== TEST DE MODELO - LLUVIA ===")

# Pedir valores al usuario
temperatura = float(input("Temperatura (°C): "))
humedad = float(input("Humedad (%): "))
presion = float(input("Presión (hPa): "))
uv = float(input("UV: "))

# Crear dataframe con los nombres de columnas correctos
X = pd.DataFrame([{
    "temperatura": temperatura,
    "humedad": humedad,
    "presion": presion,
    "uv": uv
}])

# Predicción
pred = model.predict(X)[0]
prob = model.predict_proba(X)[0][1]   # probabilidad de lluvia (clase 1)

# Resultado
print("\nResultado:")
print(f"Lloverá: {'SI' if pred == 1 else 'NO'}")
print(f"Probabilidad: {prob * 100:.2f}%")
