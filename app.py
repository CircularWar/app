import streamlit as st
import pickle
import os
import matplotlib.pyplot as plt

st.set_page_config(page_title="CircularWar ♻️", page_icon="♻️", layout="centered")

# --- ESTILO DECORATIVO ---
st.markdown("""
<style>
.main { background-color: #F0FFF4; }
h1 { color: #14532D; text-align: center; }
.tarjeta { background: white; padding: 20px; border-radius: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); margin-bottom: 15px; }
.resultado { background: linear-gradient(135deg, #16A34A, #22C55E); color: white; padding: 25px; border-radius: 20px; text-align: center; }
.porcentaje { font-size: 38px; font-weight: bold; }
.boton button { background-color: #16A34A !important; color: white !important; border-radius: 15px !important; height: 55px !important; font-size: 18px !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>♻️ CircularWar</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px;'>Tu app de reciclaje inteligente</p>", unsafe_allow_html=True)

# --- CARGAR MODELO SI EXISTE ---
modelo = None
if os.path.exists("modelo_final.pkl"):
    try:
        with open("modelo_final.pkl", "rb") as f:
            modelo = pickle.load(f)
        st.success("✅ Modelo conectado: modelo_final.pkl")
    except:
        st.warning("⚠️ Modelo encontrado pero no se pudo leer, usando reglas")
else:
    st.info("ℹ️ Usando cálculo con reglas - sube tu modelo_final.pkl para usar el entrenado")

# --- FORMULARIO ---
st.markdown('<div class="tarjeta">', unsafe_allow_html=True)
st.markdown("### 📦 Datos del pedido")
material = st.selectbox("Material", ["Cartón", "PET", "Plástico", "Vidrio", "Metal", "Papel"])
kilos = st.number_input("Kilos", min_value=1, value=100)
ciudad = st.selectbox("Ciudad", ["Medellín", "Bogotá", "Cali", "Barranquilla", "Otra"])
precio_compra = st.number_input("¿A cuánto compras el kilo? ($)", min_value=0, value=500)
st.markdown('</div>', unsafe_allow_html=True)

# --- CALCULO ---
precios_venta = {"Cartón": 1200, "PET": 1800, "Plástico": 1500, "Vidrio": 800, "Metal": 3500, "Papel": 900}
precio_venta_kilo = precios_venta[material]

# Si hay modelo, intentar usarlo (si no, usa reglas)
if modelo is not None:
    try:
        # Intenta predecir, si falla usa reglas
        pred = modelo.predict([[kilos, precio_compra]])[0]
        precio_venta_kilo = float(pred)
    except:
        pass

if st.button("✨ CALCULAR PRECIO", use_container_width=True):
    total_compra = kilos * precio_compra
    total_venta = kilos * precio_venta_kilo
    ganancia = total_venta - total_compra
    # Todo en PORCENTAJE, no en grados
    margen_pct = (ganancia / total_venta * 100) if total_venta > 0 else 0
    costo_pct = (total_compra / total_venta * 100) if total_venta > 0 else 0
    ganancia_pct = 100 - costo_pct

    st.markdown(f"""
    <div class="resultado">
        <div style="font-size:18px;">💰 PRECIO DE VENTA TOTAL</div>
        <div style="font-size:38px; font-weight:bold;">${total_venta:,.0f}</div>
        <div style="font-size:18px;">Precio por kilo: ${precio_venta_kilo:,.0f}</div>
        <hr>
        <div>🎯 Ganancia: ${ganancia:,.0f}</div>
        <div class="porcentaje">{margen_pct:.1f}% de margen</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("📦 Kilos", f"{kilos}")
    c2.metric("💸 Costo", f"${total_compra:,.0f}")
    c3.metric("📈 Margen", f"{margen_pct:.1f}%")

    # --- GRAFICA EN PORCENTAJE (ANGULOS COMO %) ---
    st.markdown("### 🥧 Reparto en porcentaje")
    st.write(f"De cada 100% que vendes: **{costo_pct:.1f}%** es costo y **{ganancia_pct:.1f}%** es ganancia")

    fig, ax = plt.subplots()
    valores = [costo_pct, ganancia_pct]
    etiquetas = [f"Costo\n{costo_pct:.1f}%", f"Ganancia\n{ganancia_pct:.1f}%"]
    colores = ["#FBBF24", "#16A34A"]
    # autopct muestra el porcentaje, no el ángulo en grados
    ax.pie(valores, labels=etiquetas, autopct="%1.1f%%", colors=colores, startangle=90, wedgeprops=dict(width=0.45))
    ax.set_title("Reparto en % - No en grados")
    st.pyplot(fig)

    st.markdown(f"""
    <div class="tarjeta">
        <b>Resumen en %:</b><br>
        ✅ Costo: {costo_pct:.1f}%<br>
        ✅ Ganancia: {ganancia_pct:.1f}%<br>
        ✅ Margen total: {margen_pct:.1f}%
    </div>
    """, unsafe_allow_html=True)
