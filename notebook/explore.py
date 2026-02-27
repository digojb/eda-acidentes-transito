# %%
import pandas as pd

df = pd.read_csv("../data/accidents_2017_to_2023_portugues.csv")
df.head()

# %%
df.info()
df.isnull().sum().sort_values(ascending=False)

# %%
df = df.drop(["delegacia", "br", "km"], axis=1)
df["data_inversa"] = pd.to_datetime(df["data_inversa"])
df["data_inversa"] = pd.to_datetime(df["data_inversa"].astype(str) + " " + df["horario"].astype(str))
df.drop("horario", axis=1, inplace=True)
# %%
df["uf"].value_counts()
# %%
import seaborn as sns
import matplotlib.pyplot as plt

top_states = df['uf'].value_counts().head(10)
top_states
# %%
df["hora"] = df["data_inversa"].dt.hour
contagem_hora = df["hora"].value_counts()
contagem_hora

# %%
df["mes"] = df["data_inversa"].dt.month
#%%
sns.countplot(x='mes', data=df)
plt.title("Acidentes por Mês")
plt.show()
df.head(1)

# %%
clima = df["condicao_metereologica"].value_counts()
clima
# %%

df.groupby(by="uf")[["mortos", "pessoas"]].sum().sort_values(by="mortos", ascending=False)

#%%
#TAXA DE MORTALIDADE POR UF
taxa = df.groupby(by="uf").agg({
    "mortos": "sum",
    "pessoas": "sum"
}).sort_values(by="mortos", ascending=False)
taxa["taxa_mortalidade"] = taxa["mortos"] / taxa["pessoas"]
taxa["taxa_mortalidade"].sort_values(ascending=False)

# %%
df.groupby(by="dia_semana")[["mortos"]].sum().sort_values(by="mortos", ascending=False)
#%%
#FASE DO DIA X SEVERIDADE
df.groupby(by="fase_dia")[["mortos","feridos_graves"]].sum().sort_values(by="mortos", 
                                                            ascending=False)
#%%
#CONDIÇÃO METEREOLÓGICA X SEVERIDADE
df.groupby(by="condicao_metereologica").agg({
    "mortos": "sum",
    "feridos_graves": "sum",
}).sort_values(by=["mortos", "feridos_graves"], ascending=False)
#%%
df.groupby(by="tipo_acidente")[["mortos"]].sum().sort_values("mortos", ascending=False)
#%%
taxa_tipo = df.groupby("tipo_acidente").agg({
    "mortos": "sum",
    "data_inversa": "count"
})
taxa_tipo["taxa_mortalidade_tipo"] = taxa_tipo["mortos"] / taxa_tipo["data_inversa"]
taxa_tipo["taxa_mortalidade_tipo"].sort_values(ascending=False)
# %%
#TIPO DE PISTA X GRAVIDADE
df.groupby(by="tipo_pista")["mortos"].sum().sort_values(ascending=False)
#%%
df.groupby(by="tracado_via")["mortos"].sum().sort_values(ascending=False)
# %%
df[["veiculos", "mortos"]].corr(numeric_only=True)
# %%
df[["pessoas", "feridos"]].corr(numeric_only=True)
#%%
df.groupby(by="veiculos")[["mortos"]].mean().sort_values(by="mortos", ascending=False)
#%%
df.sort_values(by="veiculos", ascending=False)
#%%
#CALCULAR SEVERIDADE
df["indice_severidade"] = (
    df["mortos"] * 6  +
    df["feridos_graves"] * 5 +
    df["feridos_leves"] * 0.3
)
df[["mortos", "feridos_graves", "feridos_leves", "indice_severidade"]].sort_values(by="indice_severidade", ascending=False).head(10)

# %%
df["indice_severidade"].describe()
# %%
