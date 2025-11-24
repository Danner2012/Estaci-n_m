import joblib
import pandas as pd

# Cargar modelo
model = joblib.load("modelo_sol.pkl")

print("=== TEST DE MODELO - SOL ===")

# Pedir valores al usuario
temperatura = float(input("Temperatura (°C): "))
humedad = float(input("Humedad (%): "))
presion = float(input("Presión (hPa): "))
uv = float(input("UV: "))

# Crear dataframe con las columnas correctas
X = pd.DataFrame([{
    "temperatura": temperatura,
    "humedad": humedad,
    "presion": presion,
    "uv": uv
}])

# Predicción
pred = model.predict(X)[0]
prob = model.predict_proba(X)[0][1]

# Resultado final
print("\nResultado:")
print(f"Habrá sol: {'SI' if pred == 1 else 'NO'}")
print(f"Probabilidad: {prob*100:.2f}%")
