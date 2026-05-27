import streamlit as st
import pandas as pd

st.set_page_config(page_title="Caracal Nutrition - Simulador", layout="wide")

st.title("📊 Caracal Nutrition - Simulador Financiero Interactivo")
st.markdown("### Modelo Operacional: 1 Nodo Robótico Premium (JK86) en Hospital Base")
st.write("Mueve las barras de la izquierda para proyectar ganancias, cambiar precios o ajustar costos.")

# --- BARRA LATERAL CONTROLES ---
st.sidebar.header("⚙️ Variables del Negocio")

st.sidebar.subheader("Ventas y Precios")
ventas_diarias = st.sidebar.slider("Ventas Diarias (Batidos)", min_value=5, max_value=100, value=30, step=5)
precio_venta = st.sidebar.slider("Precio de Venta ($ CLP)", min_value=1500, max_value=5000, value=3000, step=100)

st.sidebar.subheader("Costos Variables (CMV)")
costo_insumo_unidad = st.sidebar.slider("Costo Insumos por Vaso ($) [Polvos, vaso, tapa, agua]", min_value=500, max_value=1500, value=900, step=50)
comision_tarjeta_pct = st.sidebar.slider("Comisión Pasarela Pago (%)", min_value=1.0, max_value=4.0, value=2.5, step=0.1) / 100

st.sidebar.subheader("Costos Fijos Mensuales")
costo_telemetria = st.sidebar.slider("Telemetría y Conectividad ($)", min_value=10000, max_value=100000, value=62000, step=1000)
costo_contador = st.sidebar.number_input("Honorarios Contador ($)", value=60000, step=5000)
costo_luz = st.sidebar.number_input("Consumo Eléctrico Máquina ($)", value=25000, step=5000)
costo_logistica = st.sidebar.number_input("Ruta, Bencina y Piso Hospital ($)", value=150000, step=10000)

# --- MATEMÁTICA FINANCIERA ---
ventas_mensuales = ventas_diarias * 30
ingreso_bruto_mensual = ventas_mensuales * precio_venta

ingreso_neto_mensual = ingreso_bruto_mensual / 1.19
iva_debito_mensual = ingreso_bruto_mensual - ingreso_neto_mensual

costo_insumos_total = ventas_mensuales * costo_insumo_unidad
comision_tarjeta_total = ingreso_bruto_mensual * comision_tarjeta_pct
total_costos_variables = costo_insumos_total + comision_tarjeta_total

total_costos_fijos = costo_telemetria + costo_contador + costo_luz + costo_logistica

utilidad_neta = ingreso_neto_mensual - total_costos_variables - total_costos_fijos
margen_neto_pct = (utilidad_neta / ingreso_bruto_mensual) * 100 if ingreso_bruto_mensual > 0 else 0

# --- DESPLIEGUE DE MÉTRICAS ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Facturación Bruta", f"$ {ingreso_bruto_mensual:,.0f} CLP")
col2.metric("🏛️ Provisión IVA Débito", f"$ {iva_debito_mensual:,.0f} CLP")
col3.metric("🔥 Utilidad Neta (Tu Bolsillo)", f"$ {utilidad_neta:,.0f} CLP")
col4.metric("📈 Margen Neto Real", f"{margen_neto_pct:.1f} %")

if utilidad_neta > 1000000:
    st.success("🚀 ¡Escenario Excelente! Superas el millón de pesos líquidos mensuales con este volumen.")
elif utilidad_neta > 0:
    st.warning("⚠️ Negocio sustentable, pero el margen está ajustado. Vigila los costos fijos.")
else:
    st.error("🚨 Escenario en PÉRDIDA. Sube el precio del batido o incrementa las ventas mínimas.")

# TABLA DETALLADA
st.subheader("📋 Desglose de la Estructura de Costos")
datos_tabla = {
    "Concepto Financiero": [
        "INGRESOS BRUTOS (Venta con IVA)",
        "(-) IVA Débito Fiscal (19%)",
        "INGRESOS NETOS (Venta Real)",
        "(-) Costo de Insumos (Proteína, Vasos, Agua)",
        "(-) Comisión Tarjetas (Transbank/Redelcom)",
        "(-) Telemetría y Conectividad (Inbyte/Nayax)",
        "(-) Servicio de Contabilidad",
        "(-) Consumo Eléctrico Estimado",
        "(-) Logística de Reposición y Ruta",
        "💸 UTILIDAD NETA LÍQUIDA"
    ],
    "Monto Mensual": [
        f"$ {ingreso_bruto_mensual:,.0f}",
        f"-$ {iva_debito_mensual:,.0f}",
        f"$ {ingreso_neto_mensual:,.0f}",
        f"-$ {costo_insumos_total:,.0f}",
        f"-$ {comision_tarjeta_total:,.0f}",
        f"-$ {costo_telemetria:,.0f}",
        f"-$ {costo_contador:,.0f}",
        f"-$ {costo_luz:,.0f}",
        f"-$ {costo_logistica:,.0f}",
        f"$ {utilidad_neta:,.0f}"
    ],
    "Proporción": [
        "100.0%",
        f"-{ (iva_debito_mensual/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"{ (ingreso_neto_mensual/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (costo_insumos_total/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (comision_tarjeta_total/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (costo_telemetria/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (costo_contador/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (costo_luz/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"-{ (costo_logistica/ingreso_bruto_mensual)*100:.1f}%" if ingreso_bruto_mensual > 0 else "0%",
        f"{margen_neto_pct:.1f}%"
    ]
}
st.table(pd.DataFrame(datos_tabla))

# GRÁFICO
st.subheader("📊 Distribución Visual de Cada Peso que Entra")
grafico_data = pd.DataFrame({
    "Flujos": ["Bolsillo (Utilidad)", "IVA (Estado)", "Insumos (Fábrica)", "Costos Fijos", "Comisión Banco"],
    "Pesos CLP": [max(0, utilidad_neta), iva_debito_mensual, costo_insumos_total, total_costos_fijos, comision_tarjeta_total]
})
st.bar_chart(data=grafico_data, x="Flujos", y="Pesos CLP")

# PUNTO DE EQUILIBRIO
precio_neto_un = precio_venta / 1.19
comision_un = precio_venta * comision_tarjeta_pct
margen_contribución = precio_neto_un - costo_insumo_unidad - comision_un
if margen_contribución > 0:
    breakeven = int(total_costos_fijos / margen_contribución) + 1
    st.info(f"💡 Punto de Equilibrio: Necesitas vender mínimo **{breakeven} batidos al mes** (aprox. {int(breakeven/30)+1} al día) para cubrir costos fijos y no perder dinero.")