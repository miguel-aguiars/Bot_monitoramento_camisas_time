import streamlit as st
import pandas as pd

st.title("⚽ Promoções de Camisas")

df = pd.read_csv("produtos.csv")

st.write(f"Total de itens: {len(df)}")

df["preco_num"] = df["preco"].str.replace("R$ ", "").astype(float)
df = df.sort_values(by="preco_num")

max_preco = st.slider("Preço máximo", 0, 500, 200)

df = df[df["preco_num"] <= max_preco]

for _, row in df.iterrows():
    st.subheader(row["nome"])
    st.write(f"💰 {row['preco']}")
    st.markdown(f"[🔗 Ver produto]({row['link']})")
    if row["preco_num"] < 100:
        st.success("🔥 PROMOÇÃO")    
    st.divider()        