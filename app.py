import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Causas de la Corrupción en Perú", layout="centered")

st.title("Causas principales de la corrupción en Perú")
st.markdown(
    "Esta aplicación resume las principales causas estructurales y coyunturales de la corrupción en Perú. "
    "Los apartados ofrecen explicaciones breves y recursos para profundizar (bibliografía recomendada)."
)

# Data: simplified causal factors and short metadata (these son resúmenes para la app)
causas = [
    {
        "clave": "Debilidad institucional",
        "detalle": (
            "Órganos con baja capacidad técnica y controles internos insuficientes; déficits en la fiscalización "
            "y en la independencia de poderes que facilitan prácticas irregulares."
        ),
    },
    {
        "clave": "Captura del Estado / Clientelismo",
        "detalle": (
            "Empresas o grupos políticos que influyen para obtener contratos, favores o impunidad; redes clientelares "
            "y prácticas de nepotismo."
        ),
    },
    {
        "clave": "Opacidad en la contratación pública",
        "detalle": (
            "Procesos de contratación poco transparentes, falta de competencia real y uso de adjudicaciones directas o "
            "contratos sin supervisión adecuada, especialmente en obra pública."
        ),
    },
    {
        "clave": "Impunidad y debilidad del sistema judicial",
        "detalle": (
            "Procesos judiciales lentos, sanciones insuficientes y problemas de independencia que reducen el riesgo percibido "
            "de ser sancionado por actos corruptos."
        ),
    },
    {
        "clave": "Desigualdad y exclusión social",
        "detalle": (
            "Poblaciones marginadas con menor acceso a servicios y representación política; la desigualdad favorece prácticas "
            "informales y rent-seeking."
        ),
    },
    {
        "clave": "Cultura de la impunidad y normalización",
        "detalle": (
            "Aceptación social de prácticas corruptas como parte del comercio cotidiano o la política; baja denuncia ciudadana."
        ),
    },
]

# Interactive list
st.header("Causas (interactivas)")
for c in causas:
    with st.expander(c['clave']):
        st.write(c['detalle'])
        st.write("Ejemplos (resumidos):")
        if c['clave'] == "Debilidad institucional":
            st.write("- Falta de capacidad técnica en entidades públicas; recursos limitados de control interno.")
        elif c['clave'] == "Captura del Estado / Clientelismo":
            st.write("- Redes que influyen en asignación de contratos y cargos públicos.")
        elif c['clave'] == "Opacidad en la contratación pública":
            st.write("- Adjudicaciones sin licitación; subcontratos con empresas vinculadas.")
        elif c['clave'] == "Impunidad y debilidad del sistema judicial":
            st.write("- Casos emblemáticos con sanciones débiles o procesos eternos.")
        elif c['clave'] == "Desigualdad y exclusión social":
            st.write("- Poblaciones que recurren a intermediarios informales para acceder a servicios.")
        elif c['clave'] == "Cultura de la impunidad y normalización":
            st.write("- Baja denuncia y aceptación de pagos informales como ""costumbre"".)

# Small visual: simplified CPI score and ranking (example numbers)
st.header("Indicador de referencia (ejemplo)")
st.markdown(
    "A modo ilustrativo incluimos el índice de percepción de corrupción (CPI) general y una comparación regional sintetizada. "
    "Estos valores son ilustrativos y deben actualizarse desde fuentes oficiales para análisis riguroso."
)

cpi_df = pd.DataFrame({
    'País': ['Perú', 'Promedio América Latina', 'Chile', 'Colombia'],
    'CPI_score': [31, 40, 67, 39],
})

st.dataframe(cpi_df)

# Plot
fig, ax = plt.subplots()
ax.bar(cpi_df['País'], cpi_df['CPI_score'])
ax.set_ylabel('CPI (0 = muy corrupto, 100 = muy limpio)')
ax.set_ylim(0,100)
ax.set_title('Índice de Percepción de Corrupción (ejemplo)')
for i, v in enumerate(cpi_df['CPI_score']):
    ax.text(i, v+1, str(v), ha='center')
st.pyplot(fig)

# Short diagnosis & recomendaciones
st.header("Diagnóstico breve y recomendaciones")
st.markdown(
    "**Diagnóstico**: la corrupción en Perú responde a una combinación de factores estructurales (desigualdad, captura del Estado, opacidad) "
    "y fallas operativas (contratación pública, controles débiles, impunidad).\n\n"
    "**Recomendaciones (resumidas)**:\n"
    "1. Fortalecer controles internos y capacidades técnicas en entidades públicas.\n"
    "2. Aumentar la transparencia en la contratación pública (sumar contratación electrónica y contratación abierta).\n"
    "3. Mejorar independencia y recursos del sistema fiscal y judicial.\n"
    "4. Políticas de inclusión y reducción de desigualdades que limiten incentivos para prácticas informales.\n"
    "5. Campañas públicas para cambiar normas sociales sobre corrupción y facilitar denuncias protegidas."
)

# Export summary
st.header("Exportar resumen")
summary_text = "\n".join([f"- {c['clave']}: {c['detalle']}" for c in causas])
if st.button('Copiar resumen al portapapeles (navegador)'):
    st.write('Usa Ctrl+C en el cuadro siguiente:')
    st.code(summary_text)

st.download_button('Descargar resumen (.txt)', summary_text, file_name='resumen_causas_corrupcion_peru.txt')

# Sources (recomendadas para profundizar) -- en la app incluimos títulos pero no URLs (puedes añadirlas si lo deseas)
st.caption('Fuentes recomendadas: Transparency International (CPI), World Bank, estudios académicos sobre corrupción en Perú y reportes periodísticos investigativos.')

st.markdown('---')
st.caption('Esta app es un resumen informativo: para análisis académico o diagnóstico operacional, consulte los documentos primarios y datos oficiales.')
