import pandas as pd
import random

def generar_dato_sol(sol):
    if sol == 1:
        # Patrones cuando hay SOL (realistas)
        temperatura = round(random.uniform(25, 34), 1)
        humedad = random.randint(20, 55)
        presion = round(random.uniform(1012, 1025), 1)
        uv = round(random.uniform(5, 10), 1)
    else:
        # Patrones cuando NO hay sol (nublado)
        temperatura = round(random.uniform(15, 25), 1)
        humedad = random.randint(70, 100)
        presion = round(random.uniform(980, 1010), 1)
        uv = round(random.uniform(0, 2), 1)

    return {
        "temperatura": temperatura,
        "humedad": humedad,
        "presion": presion,
        "uv": uv,
        "sol": sol
    }

# Generar dataset
datos = []

for _ in range(10000):
    sol = 1 if random.random() < 0.5 else 0
    datos.append(generar_dato_sol(sol))

df = pd.DataFrame(datos)

# Guardar CSV compatible con Excel Latino
df.to_csv("dataset_sol_generado.csv", index=False, sep=';', encoding='utf-8-sig')

print("Dataset de sol generado:", len(df), "registros")
