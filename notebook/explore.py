# %%
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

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
top_states = df['uf'].value_counts().head(10)
top_states
plt.bar(top_states.index, top_states.values, color='purple')
# %%
df["hora"] = df["data_inversa"].dt.hour
contagem_hora = df["hora"].value_counts()
contagem_hora

# %%
df["mes"] = df["data_inversa"].dt.month
#%%
contagem = df["mes"].value_counts().sort_index()
plt.bar(contagem.index, contagem.values, color='purple')
plt.xticks(contagem.index, ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"])
plt.title("Acidentes por Mês")
plt.show()
# %%
df.groupby(by="uf")[["mortos", "pessoas"]].sum().sort_values(by="mortos", ascending=False)

# %%
def calcular_taxa_mortalidade(df, grupo):
    taxa = df.groupby(grupo).agg({
        "mortos": "sum",
        "pessoas": "sum"
    })
    taxa["taxa_mortalidade"] = taxa["mortos"] / taxa["pessoas"]

    return taxa.sort_values(by="taxa_mortalidade", ascending=False)

taxa_uf = calcular_taxa_mortalidade(df, "uf") 
taxa_uf
taxa_tipo_acidente = calcular_taxa_mortalidade(df, "tipo_acidente")
taxa_tipo_acidente
df.groupby("tipo_acidente")["mortos"].sum().sort_values().plot(kind="barh")

# %%
df.groupby(by="dia_semana")[["mortos"]].sum().sort_values(by="mortos", ascending=False)
index = df["dia_semana"].value_counts().index
values = df["dia_semana"].value_counts().values
plt.barh(index, values, color='purple')
#%%
#FASE DO DIA X mortos e feridos graves
df.groupby(by="fase_dia")[["mortos","feridos_graves"]].sum().sort_values(by="mortos", ascending=False)

# %%
proporcao_fase_dia = df["fase_dia"].value_counts(normalize=True) * 100
proporcao_fase_dia
#%%
taxa_tipo = df.groupby("tipo_acidente").agg({
    'mortos': "sum",
    "data_inversa": "count"

})
taxa_tipo["taxa_mortos_tipo"] = (taxa_tipo["mortos"] / taxa_tipo["data_inversa"]) * 100
taxa_tipo.sort_values("taxa_mortos_tipo", ascending=False)
df.groupby(["tipo_acidente", "fase_dia"])[["tipo_acidente"]].count()

#%%
#CALCULAR SEVERIDADE
df["indice_severidade"] = (
    df["mortos"] * 7.3 +
    df["feridos_graves"] * 5.3 +
    df["feridos_leves"] * 0.3
)
df[["mortos", "feridos_graves", "feridos_leves", "indice_severidade"]].sort_values(by="indice_severidade", ascending=False).head(10)

#%%
#Severidade media por cidade "Onde os acidentes tendem a ser mais graves?"
df.groupby(["municipio", "uf"])["indice_severidade"].mean().sort_values(ascending=False).head(10)

#%%
#TIPO DE PISTA X SEVERIDADE
severidade_pista = df.groupby(by="tipo_pista")["indice_severidade"].sum().sort_values(ascending=False)
severidade_pista.sort_values(ascending=False).head(1)

#%%
#CONDIÇÃO METEREOLÓGICA X SEVERIDADE
severidade_condicao = df.groupby(by="condicao_metereologica")["indice_severidade"].mean().sort_values(ascending=False)
severidade_condicao.sort_values(ascending=False).head(1)

#%%
#FASE DO DIA X SEVERIDADE
severidade_fase = df.groupby(by="fase_dia")["indice_severidade"].mean().sort_values(ascending=False)
severidade_fase.sort_values(ascending=False).head(1)

#%%
#severidade por tipo de acidente 
severidade_tipo_acidente = df.groupby(by="tipo_acidente")["indice_severidade"].mean().sort_values(ascending=False)
severidade_tipo_acidente.sort_values(ascending=False).head(1)

#TRACADO DA VIA X SEVERIDADE
severidade_tracao = df.groupby(by="tracado_via")["indice_severidade"].mean().sort_values(ascending=False)
severidade_tracao.sort_values(ascending=False).head(1)

#%%
resumo = pd.DataFrame({
    "fator": [
        "tipo_acidente",
        "fase_dia",
        "tipo_pista",
        "tracado_via"
    ],
    
    "categoria_mais_severa": [
        severidade_tipo_acidente.idxmax(),
        severidade_fase.idxmax(),
        severidade_pista.idxmax(),
        severidade_tracao.idxmax()
    ],
    
    "severidade_media": [
        severidade_tipo_acidente.max(),
        severidade_fase.max(),
        severidade_pista.max(),
        severidade_tracao.max()
    ]
})
resumo

# %%
#cidades com mais mortes
df.groupby(["municipio", "uf"])["mortos"].sum().sort_values(ascending=False).head(10)
#%%
#CONDIÇÃO METEREOLÓGICA X MORTOS E FERIDOS GRAVES
df.groupby(by="condicao_metereologica").agg({
    "mortos": "sum",
    "feridos_graves": "sum",
}).sort_values(by=["mortos", "feridos_graves"], ascending=False)
df.groupby(by="tipo_acidente")[["mortos"]].sum().sort_values("mortos", ascending=False)

#%%
#TRACADO DA VIA X MORTOS
df.groupby(by="tracado_via")["mortos"].sum().sort_values(ascending=False)
# %%
df[["veiculos", "mortos"]].corr(numeric_only=True)
#%%
df.groupby(by="veiculos")[["mortos"]].mean().sort_values(by="mortos", ascending=False)

# %%
df["indice_severidade"].describe()
# %%
ordem = [
    "segunda-feira",
    "terça-feira",
    "quarta-feira",
    "quinta-feira",
    "sexta-feira",
    "sábado",
    "domingo"
]
tabela = pd.crosstab(df["hora"], df["dia_semana"])
tabela = tabela[ordem]
sns.heatmap(tabela, annot=True, fmt="d", cmap="Reds")
plt.title("Acidentes por Hora e Dia da Semana")
plt.xlabel("Dia da Semana")
plt.ylabel("Hora do Dia")
plt.show()
# %%
#severidade media por hora
severidade_hora = df.groupby(by="hora")["indice_severidade"].mean().sort_values(ascending=False)
plt.bar(severidade_hora.index, severidade_hora.values, color='purple')
plt.title("Severidade Média por Hora do Dia")
plt.xlabel("Hora do Dia")
plt.ylabel("Severidade Média")
# %%
df.columns
# %%
