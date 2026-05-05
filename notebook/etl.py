# %%
import pandas as pd

df = pd.read_csv("../data/accidents_2017_to_2023_portugues.csv")

print(df.info())

print("Limpeza e tratamento de dados...")
df = df.drop(["delegacia"], axis=1, errors="ignore")

print("Tratamento de data e hora...")
df["data_inversa"] = pd.to_datetime(df["data_inversa"])

# combinar data + hora
df["data_inversa"] = pd.to_datetime(
    df["data_inversa"].astype(str) + " " + df["horario"].astype(str),
    errors="coerce"
)

df.drop("horario", axis=1, inplace=True)

# Criar colunas temporais (IMPORTANTE pro Power BI)
df["ano"] = df["data_inversa"].dt.year
df["mes"] = df["data_inversa"].dt.month
df["dia"] = df["data_inversa"].dt.day
df["hora"] = df["data_inversa"].dt.hour

cols_numericas = ["mortos", "feridos_graves", "feridos_leves", "pessoas", "veiculos"]

for col in cols_numericas:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# substituir NaN por 0
df[cols_numericas] = df[cols_numericas].fillna(0)

# Criar índice de severidade
df["indice_severidade"] = (
    df["mortos"] * 7.3 +
    df["feridos_graves"] * 5.3 +
    df["feridos_leves"] * 0.3
)
df["indice_severidade"] = df["indice_severidade"].round(2)

df["indice_severidade"].describe()

df = df[df["indice_severidade"] < 1000]
df["indice_severidade"] = df["indice_severidade"].astype(float)

df[df["indice_severidade"] > 1000]

print("Tratando valores nulos...")
df = df.fillna({
    "mortos": 0,
    "feridos_graves": 0,
    "feridos_leves": 0,
    "pessoas": 0,
    "veiculos": 0
})

print("Exportando arquivo tratado...")
df.to_csv(
    "../data/acidentes_tratados.csv",
    index=False,
    sep=";",
    decimal=","
)

print("Arquivo exportado com sucesso!")
# %%
