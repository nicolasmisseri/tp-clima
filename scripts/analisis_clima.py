# scripts/analisis_clima.py
import pandas as pd
import matplotlib.pyplot as plt
import os

# Cargar datos
df = pd.read_csv('datos/temperaturas.csv')

# Calcular indicadores
temp_promedio = df['temp'].mean()
temp_max = df['temp'].max()
temp_min = df['temp'].min()

# Gráfico
plt.figure(figsize=(10,5))
plt.plot(df['fecha'], df['temp'])
plt.title('Evolución de temperatura')
plt.savefig('resultados/grafico_temp.png')

# Guardar resultados
with open('resultados/resumen.txt', 'w') as f:
    f.write(f"Temp promedio: {temp_promedio}\n")
    f.write(f"Temp máxima: {temp_max}\n")
    f.write(f"Temp mínima: {temp_min}\n")