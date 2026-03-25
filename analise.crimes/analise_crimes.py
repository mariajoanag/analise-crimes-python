import pandas as pd

import matplotlib.pyplot as plt

print("Iniciando analise...")

import os

base_dir = os.path.dirname(__file__)
arquivo = os.path.join(base_dir, "Chicago_Crimes_2012_to_2017.csv")

df = pd.read_csv(arquivo, low_memory=False)

print("Dataset carregado com sucesso!")

print("\n5 primeiras linhas:")
print(df.head())

print("\n5 últimas linhas:")
print(df.tail())

print("\nInformações do dataset:")
print(df.info())

print("\nNúmero de linhas e colunas:")
print(df.shape)

print("\nNomes das colunas:")
print(df.columns)

print("\nTipos de dados:")
print(df.dtypes)

print("\nNúmero de registros:")
print(len(df))

print("\nTipos de crime:")
print(df["Primary Type"].unique())

print("\nCrimes por tipo:")
print(df["Primary Type"].value_counts())

print("\nEstatísticas básicas:")
print(df.describe())


with open("relatorio.txt", "w", encoding="utf-8") as f:
    
    f.write("RELATORIO DE CRIMES\n\n")
    
    f.write("Tipos de crimes mais comuns:\n")
    f.write(str(df["Primary Type"].value_counts().head(10)))
    
    f.write("\n\nRegiões mais perigosas:\n")
    f.write(str(df["District"].value_counts().head(10)))
    
    f.write("\n\nCrimes por tipo:\n")
    f.write(str(df["Primary Type"].value_counts()))

    crimes_ano = df["Year"].value_counts().sort_index()

crimes_ano.plot(kind="bar")
plt.title("Crimes por Ano")
plt.xlabel("Ano")
plt.ylabel("Quantidade")
plt.show()

top_crimes = df["Primary Type"].value_counts().head(10)

top_crimes.plot(kind="bar")
plt.title("Top 10 Tipos de Crimes")
plt.xlabel("Tipo")
plt.ylabel("Quantidade")
plt.show()

perigosas = df["District"].value_counts().head(10)

perigosas.plot(kind="bar")
plt.title("Regiões mais perigosas")
plt.xlabel("Distrito")
plt.ylabel("Crimes")
plt.show()

df["Date"] = pd.to_datetime(df["Date"])

evolucao = df.groupby(df["Date"].dt.year).size()

evolucao.plot()
plt.title("Evolução da criminalidade ao longo do tempo")
plt.xlabel("Ano")
plt.ylabel("Quantidade")
plt.show()

