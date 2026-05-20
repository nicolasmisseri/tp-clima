import pandas as pd

# Load the data
df = pd.read_csv('datos/temperaturas.csv')

# Calculate the average temperature using the 'Mean' column
temp_promedio = df['Mean'].mean()

print(f'La temperatura promedio es: {temp_promedio:.2f}')
