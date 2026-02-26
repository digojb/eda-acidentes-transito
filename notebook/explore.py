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

sns.barplot(x=top_states.values, y=top_states.index)
plt.title("Top 10 Estados com mais acidentes")
plt.show()
# %%
df["hora"] = df["data_inversa"].dt.hour
contagem_hora = df["hora"].value_counts()
sns.barplot(x=contagem_hora.index, y=contagem_hora.values)
plt.title("Acidentes por Hora do Dia")
plt.xlabel("Hora")
plt.ylabel("Quantidade de Acidentes")
plt.show()
# %%

df["mes"] = df["data_inversa"].dt.month
#%%
sns.countplot(x='mes', data=df)
plt.title("Acidentes por Mês")
plt.show()
df.head(1)

# %%

