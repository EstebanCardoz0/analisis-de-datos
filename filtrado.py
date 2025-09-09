import pandas as pa

df= pa.read_csv("RR_HH_limpio.csv")

# print(df.head())

# print(df[df["REMUNERACION"]>400000])

# print(df[(df["AREA"]=="Tecnología") & (df["REMUNERACION"]>350000) ])

# print(df[df["PUESTO"].str.contains("Analista", na=False)])

# print(df[["NOMBRE", "AREA"]])

# print(df.sort_values("REMUNERACION", ascending=False))

# Probá armar un filtro que te muestre los empleados del área “Ventas” que ganan menos de 500 000, pero mostrando solo sus nombres y sueldos.

# filtro = (df["AREA"] == "Ventas") & (df["REMUNERACION"] < 500000)
# print(df.loc[filtro, ["NOMBRE", "REMUNERACION"]])


# Mostrar solo los nombres y puestos de los empleados del área Tecnología que tengan una remuneración mayor a 400 000.

filtro= (df["REMUNERACION"]>400000) & (df["AREA"]=="Tecnología")
print(df.loc[filtro, ["NOMBRE", "PUESTO"]])

# Mostrar el nombre, área y comida favorita de los empleados que no tengan área (es decir, donde originalmente había NaN y quedó “Sin área”).

filtro1= (df["AREA"]== "Sin área")
print(df.loc[filtro1, ["NOMBRE","AREA","COMIDA_FAVORITA"]])

# Mostrar los nombres y sueldos de todos los empleados que ganen 300 000 o menos, ordenados de menor a mayor remuneración.

filtro2= df["REMUNERACION"]<= 300000
df_filtrado= df.loc[filtro2, ["NOMBRE", "REMUNERACION"]]
df_ordenado= df_filtrado.sort_values("REMUNERACION")

print(df_ordenado)