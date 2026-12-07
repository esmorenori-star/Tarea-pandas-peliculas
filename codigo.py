import pandas as pd
import matplotlib.pyplot as plt

lectura=pd.read_csv('./peliculas.csv')

dataframe={
    'Titulo':[lectura["titulo"]],
    'Genero':[lectura["genero"]],
    'Calificacion':[lectura["calificacion"]]

}

#Creación de columna
es_clasica=lectura["anio"]<1995
lectura["Clasica"]=es_clasica.map({True:"Si",False:"No"})

apreciacion=[]

for calif in lectura["calificacion"]:
    if calif>8.5:
        apreciacion.append("Excelente")

    elif calif>7.0:
        apreciacion.append("Buena")

    elif calif>5.0:
        apreciacion.append("Regular")

    elif calif>3.0:
        apreciacion.append("Mala")

    elif calif>=0.0:
        apreciacion.append("Pésima")

    else:
        apreciacion.append("Sin clasificación")

lectura["Apreciacion"]=apreciacion

lectura.to_csv("Peliculas_editado.csv",index=False)




rgb_255 = (146, 15, 229)
rgba_norm = (rgb_255[0]/255, rgb_255[1]/255, rgb_255[2]/255, 0.6)
prom_genero=lectura.groupby("genero")["calificacion"].mean()
plt.figure()
plt.bar(prom_genero.index, prom_genero.values, color=rgba_norm)

plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Promedio")
plt.xticks(rotation=45, ha="right")
plt.savefig("./generosCalificaciones.png",
    dpi=300, 
    bbox_inches="tight")

plt.show()

rgb_255 = (255, 194, 16)
rgba_norm = (rgb_255[0]/255, rgb_255[1]/255, rgb_255[2]/255, 0.6)
cant_genero=lectura.groupby("genero").size()
plt.figure()
plt.bar(cant_genero.index, cant_genero.values, color=rgba_norm)

plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad")
plt.xticks(rotation=45, ha="right")
plt.savefig("./generosCantidad.png",
    dpi=300, 
    bbox_inches="tight")

plt.show()