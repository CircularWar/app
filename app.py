import streamlit as st

st.title("¿Qué ángulo vende más?")
st.write("Tu app para saber qué decir para vender más")

categoria = st.selectbox("¿Qué vendes?", ["Beauty & Personal Care", "Ropa", "Zapatos", "Comida"])
precio = st.number_input("¿Cuánto vale?", value=50000)
descuento = st.slider("¿Qué descuento le vas a dar?", 0, 50, 10)

if st.button("DAME MIS 3 ÁNGULOS"):
    st.subheader(f"Para {categoria} a ${precio}")
    st.write("1. **Prueba social:** Mira cuántas ya lo compraron y les encantó")
    st.write("2. **Escasez y urgencia:** Solo quedan pocos, hoy se acaba la oferta")
    st.write(f"3. **Precio y oferta:** Hoy con {descuento}% de descuento, te queda en ${precio * (1-descuento/100):.0f}")
    st.success("¡Listo! Usa ese orden para tu video o tu publicación")
