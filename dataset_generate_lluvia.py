import pandas as pd
import random

def generar_dato(lluvia):
    if lluvia == 1:
        # Patrones cuando llueve
        temperatura = round(random.uniform(15, 24), 1)
        humedad = random.randint(75, 100)
        presion = round(random.uniform(980, 1008), 1)
        uv = round(random.uniform(0, 2), 1)
    else:
        # Patrones sin lluvia
        temperatura = round(random.uniform(22, 32), 1)
        humedad = random.randint(30, 65)
        presion = round(random.uniform(1009, 1025), 1)
        uv = round(random.uniform(3, 10), 1)

    return {
        "temperatura": temperatura,
        "humedad": humedad,
        "presion": presion,
        "uv": uv,
        "lluvia": lluvia
    }

# Generar dataset
datos = []

for _ in range(10000):
    lluvia = 1 if random.random() < 0.4 else 0
    datos.append(generar_dato(lluvia))

df = pd.DataFrame(datos)

# Guardar CSV para Excel latino (punto y coma)
df.to_csv("dataset_lluvia_generado.csv", index=False, sep=';', encoding='utf-8-sig')

print("Dataset generado con éxito:", len(df), "registros")
