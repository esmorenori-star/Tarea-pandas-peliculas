import pandas as pd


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