import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Cargar dataset
df = pd.read_csv("dataset_lluvia_generado.csv", sep=';')

# Variables de entrada
X = df[['temperatura','humedad','presion','uv']]

# Variable objetivo
y = df['lluvia']

# División del dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Modelo RandomForest
model = RandomForestClassifier(n_estimators=300)
model.fit(X_train, y_train)

# Resultados
print("Precisión modelo lluvia:", model.score(X_test, y_test))

# Guardar modelo
joblib.dump(model, "modelo_lluvia.pkl")
print("Modelo guardado como modelo_lluvia.pkl")
