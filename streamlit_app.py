import streamlit as st
import pandas as pd

st.title("MRP Automático")

st.header("📦 Productos")
productos = st.data_editor(
    pd.DataFrame(columns=["Producto", "Lead Time"]),
    num_rows="dynamic"
)

st.header("🧩 BOM")
bom = st.data_editor(
    pd.DataFrame(columns=["Producto", "Componente", "Cantidad"]),
    num_rows="dynamic"
)

st.header("📊 Inventario")
inventario = st.data_editor(
    pd.DataFrame(columns=["Item", "Stock"]),
    num_rows="dynamic"
)

st.header("📅 Demanda")
demanda = st.data_editor(
    pd.DataFrame(columns=["Producto", "Periodo", "Cantidad"]),
    num_rows="dynamic"
)

if st.button("🚀 Generar MRP"):
    resultado = []

    for _, d in demanda.iterrows():
        prod = d["Producto"]
        cantidad = d["Cantidad"]

        componentes = bom[bom["Producto"] == prod]

        for _, comp in componentes.iterrows():
            item = comp["Componente"]
            uso = comp["Cantidad"]

            req = cantidad * uso

            stock_row = inventario[inventario["Item"] == item]
            stock = stock_row["Stock"].values[0] if not stock_row.empty else 0

            neto = max(0, req - stock)

            resultado.append({
                "Producto": prod,
                "Componente": item,
                "Requerimiento": req,
                "Stock": stock,
                "Neto": neto
            })

    df_resultado = pd.DataFrame(resultado)

    st.success("MRP generado")
    st.dataframe(df_resultado)
