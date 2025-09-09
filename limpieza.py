import pandas as pd # Importamos pandas y le damos el alias 'pd'

# 1. Leer el archivo CSV
df=pd.read_csv("RR_HH.csv")

print(df.isnull().sum())


# 2. ver las primeras filas (asi comprobamos que se cargó bien)
print("Primeras filas del archivo:")
print(df.head())

# 3. eliminar duplicados
df= df.drop_duplicates()

# 4. rellenar valores vacios
df["PUESTO"] = df["PUESTO"].fillna("No especificado")
df["AREA"] = df["AREA"].fillna("Sin área")

# 5. revisar cómo quedó la tabla

print("\nDespues de limpiar:")
print(df)

# 6. Guardar el resultado en un nuevo archivo
df.to_csv("RR_HH_limpio.csv", index=False)
print("\nArchivo limpio guardado como RR_HH_limpio.csv")
