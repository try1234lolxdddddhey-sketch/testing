import streamlit as st
import textwrap
from datetime import datetime

st.set_page_config(page_title="Causas de la corrupción en Perú", layout="wide")

TITLE = "Causas principales de la corrupción en Perú"

st.title(TITLE)
st.markdown("""
Esta aplicación muestra un resumen de las principales causas estructurales y prácticas que favorecen la corrupción en Perú, junto con propuestas de intervención y enlaces para documentación adicional (puedes añadir tus propias fuentes más adelante).

**Nota:** Esta app proporciona un resumen cualitativo (no numérico). Si quieres que incorpore fuentes concretas o datos estadísticos, dime y los incluyo.
""")

# Sidebar: opciones
st.sidebar.header("Opciones")
view_mode = st.sidebar.radio("Ver: ", ["Resumen", "Causas detalladas", "Intervenciones", "Descargar"])

# Contenido fijo: causas resumidas
causas_resumen = [
    ("Instituciones débiles", "Baja capacidad institucional en algunos organismos públicos para prevenir, investigar y sancionar conductas corruptas."),
    ("Impunidad y debilidad del sistema judicial", "Procesos lentos, falta de independencia y recursos en el sistema judicial que reducen el riesgo percibido de sanción."),
    ("Falta de transparencia", "Acceso limitado a información pública, registros de contratación y presupuestos que dificulta la fiscalización ciudadana."),
    ("Financiamiento político opaco", "Donaciones y financiamiento de campañas con control insuficiente, lo que puede crear conflictos de interés.") ,
    ("Clientelismo y redes informales", "Prácticas de intercambio de favores entre políticos y grupos locales que priorizan beneficios personales o de grupo sobre el interés público."),
    ("Bajos salarios y precariedad laboral en el sector público", "Remuneraciones insuficientes que pueden aumentar la vulnerabilidad frente a sobornos."),
    ("Regulación compleja y burocracia", "Reglas excesivas o poco claras que facilitan sobornos para agilizar trámites."),
    ("Contrataciones públicas opacas", "Falta de competencia real en licitaciones, proveedores vinculados a funcionarios, y debilidades en control y auditoría."),
    ("Economía informal", "Amplia informalidad que reduce trazabilidad y favorece conductas no reguladas."),
    ("Débil participación ciudadana y educación cívica", "Menor capacidad de la sociedad civil para exigir rendición de cuentas y ejercer control social.")
]

intervenciones = [
    ("Fortalecimiento institucional", "Invertir en capacidades técnicas, recursos humanos y tecnologías en entidades de control y prevención."),
    ("Independencia y eficacia judicial", "Reformas que aumenten independencia, formación y recursos del sistema de justicia y fiscales."),
    ("Mayor transparencia y datos abiertos", "Publicación proactiva de contratos, compras públicas, y ejecución presupuestal en formatos reutilizables."),
    ("Regulación del financiamiento de campañas", "Límites claros, registros públicos y sanciones para financiamiento irregular."),
    ("Modernización de compras públicas", "Plataformas electrónicas y auditorías en tiempo real para reducir discrecionalidad."),
    ("Políticas contra el clientelismo", "Promover mecanismos de contratación local transparentes y participación ciudadana en decisiones públicas."),
    ("Programas de prevención y formación ética", "Capacitación en integridad para servidores públicos y campañas públicas de concienciación."),
    ("Salarios y condiciones laborales", "Mejorar incentivos y condiciones para reducir la tentación de prácticas corruptas."),
    ("Fortalecer la sociedad civil", "Apoyar ONG, medios independientes y plataformas de denuncia segura."),
]

# Funciones auxiliares

def render_list(items):
    for title, desc in items:
        st.subheader(title)
        st.write(desc)


def generar_markdown_resumen():
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    md = [f"# {TITLE}", f"_Generado: {now}_", "\n## Resumen de causas\n"]
    for t, d in causas_resumen:
        md.append(f"### {t}\n{d}\n")
    md.append("\n## Intervenciones sugeridas\n")
    for t, d in intervenciones:
        md.append(f"### {t}\n{d}\n")
    md.append("\n> Puedes añadir referencias aquí (por ejemplo: Transparencia Internacional, ONGs nacionales, informes de auditoría, etc.)")
    return "\n".join(md)

# Vistas
if view_mode == "Resumen":
    st.header("Resumen ejecutivo")
    cols = st.columns([2,1])
    with cols[0]:
        st.markdown("Una síntesis de las causas estructurales y prácticas que alimentan la corrupción en Perú. A la derecha encontrarás una lista rápida de factores.")
        render_list(causas_resumen[:6])
    with cols[1]:
        st.markdown("**Lista rápida de factores**")
        for i, (t, _) in enumerate(causas_resumen, 1):
            st.write(f"{i}. {t}")

elif view_mode == "Causas detalladas":
    st.header("Causas detalladas")
    for title, desc in causas_resumen:
        with st.expander(title):
            st.write(desc)
            st.markdown("**Posibles señales**: Contrataciones opacas, demora en sentencias, concentraci\u00f3n de poder, etc.")
            st.markdown("**Efectos**: pérdida de confianza, menor inversión, desigualdad ampliada.")

elif view_mode == "Intervenciones":
    st.header("Intervenciones y recomendaciones")
    for title, desc in intervenciones:
        st.markdown(f"#### {title}")
        st.write(desc)
        st.markdown("**Actores clave**: Estado, sociedad civil, sector privado, organismos internacionales.")

elif view_mode == "Descargar":
    st.header("Descargar resumen como Markdown")
    md = generar_markdown_resumen()
    st.download_button("Descargar .md", data=md, file_name="resumen_causas_corrupcion_peru.md", mime="text/markdown")
    st.info("Puedes copiar el contenido y subirlo a GitHub o integrarlo en un README.md")

# Footer: llamada a la acción
st.markdown("---")
st.caption("Si quieres que incorpore referencias concretas (por ejemplo: informes de Transparencia Internacional, comisiones de auditoría o estudios académicos), indícalo y los añadiré sin inventar cifras.")

# Fin de la app

