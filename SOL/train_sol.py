import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Cargar dataset asegurando limpieza de BOM y nombres de columnas
df = pd.read_csv("dataset_sol_generado.csv", sep=';', encoding='utf-8-sig')
df.columns = df.columns.str.strip()  # elimina espacios invisibles

print("Columnas detectadas:", df.columns)

# Variables de entrada
X = df[['temperatura', 'humedad', 'presion', 'uv']]

# Variable objetivo
y = df['sol']

# División del dataset (test 20%, reproducción estable con random_state)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modelo RandomForest
model = RandomForestClassifier(n_estimators=300, random_state=42)
model.fit(X_train, y_train)

# Resultados
print("Precisión modelo sol:", model.score(X_test, y_test))

# Guardar modelo
joblib.dump(model, "modelo_sol.pkl")
print("Modelo guardado como modelo_sol.pkl")
