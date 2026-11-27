import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

st.set_page_config(
    page_title="Dashboard Rotación de Empleados",
    layout="wide"
)

st.title("Dashboard de Análisis de Rotación de Empleados")

st.markdown("""
Este dashboard presenta los resultados del análisis exploratorio realizado sobre el dataset HR Employee Attrition.
La información permite identificar patrones asociados a la permanencia y rotación de empleados dentro de la organización.
""")

df = pd.read_csv("HR-Employee-Attrition.csv")

# ==========================
# SIDEBAR - FILTROS
# ==========================

st.sidebar.header("Filtros")

departamento = st.sidebar.selectbox(
    "Seleccione un departamento",
    options=df["Department"].unique()
)

ingreso_min, ingreso_max = st.sidebar.slider(
    "Rango de ingreso mensual",
    int(df["MonthlyIncome"].min()),
    int(df["MonthlyIncome"].max()),
    (
        int(df["MonthlyIncome"].min()),
        int(df["MonthlyIncome"].max())
    )
)

# Aplicar filtros

df_filtrado = df[
    (df["Department"] == departamento)
    &
    (df["MonthlyIncome"] >= ingreso_min)
    &
    (df["MonthlyIncome"] <= ingreso_max)
]

# ==========================
# EXPLORACIÓN DE DATOS
# ==========================

st.header("Exploración de Datos")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Número de registros",
    len(df_filtrado)
)

col2.metric(
    "Ingreso promedio",
    f"${df_filtrado['MonthlyIncome'].mean():,.0f}"
)

col3.metric(
    "Desviación estándar",
    f"{df_filtrado['MonthlyIncome'].std():,.0f}"
)

st.subheader("Tabla de datos filtrados")

st.dataframe(df_filtrado)

# ==========================
# VISUALIZACIONES
# ==========================

st.header("Visualizaciones")

# --------------------------
# Gráfico 1
# Attrition por departamento
# --------------------------

st.subheader("Rotación de empleados por departamento")

fig1, ax1 = plt.subplots(figsize=(8, 5))

sns.countplot(
    data=df_filtrado,
    x="Department",
    hue="Attrition",
    ax=ax1
)

plt.xticks(rotation=15)

st.pyplot(fig1)

# --------------------------
# Gráfico 2
# JobLevel vs MonthlyIncome
# --------------------------

st.subheader("Relación entre nivel de cargo e ingreso mensual")

fig2, ax2 = plt.subplots(figsize=(8, 5))

sns.scatterplot(
    data=df_filtrado,
    x="JobLevel",
    y="MonthlyIncome",
    hue="Attrition",
    ax=ax2
)

st.pyplot(fig2)

# --------------------------
# Gráfico 3
# Age vs MonthlyIncome
# --------------------------

st.subheader("Distribución de ingresos según la edad")

fig3, ax3 = plt.subplots(figsize=(8, 5))

sns.scatterplot(
    data=df_filtrado,
    x="Age",
    y="MonthlyIncome",
    hue="Attrition",
    ax=ax3
)

st.pyplot(fig3)

# ==========================
# VALIDACIÓN ESTADÍSTICA
# ==========================

st.header("Validación Estadística")

grupo_yes = df[df["Attrition"] == "Yes"]["MonthlyIncome"]
grupo_no = df[df["Attrition"] == "No"]["MonthlyIncome"]

t_stat, p_valor = ttest_ind(
    grupo_yes,
    grupo_no,
    equal_var=False
)

st.write(f"Estadístico t: {t_stat:.4f}")
st.write(f"Valor p: {p_valor:.10f}")

if p_valor < 0.05:
    st.success(
        """
        Los resultados indican que existen diferencias significativas en los ingresos mensuales
        entre los empleados que permanecen en la empresa y aquellos que abandonan la organización.
        """
    )
else:
    st.info(
        """
        No se encontraron diferencias significativas en los ingresos mensuales entre ambos grupos.
        """
    )

    # ==========================
# HALLAZGOS
# ==========================

st.header("Hallazgos y Recomendaciones")

st.markdown("""
### ¿Qué analicé?

Se analizaron datos relacionados con empleados de una organización con el fin de comprender los factores asociados a la rotación de personal. El conjunto de datos incluye información sobre características laborales, ingresos mensuales, edad, nivel de cargo y situación de permanencia o salida de los empleados.

### ¿Qué encontré?

Los resultados muestran diferencias claras entre los empleados que permanecen en la empresa y aquellos que deciden abandonarla. Se observó que los ingresos mensuales, el nivel de cargo y algunas características laborales presentan patrones distintos según la condición de permanencia.

Adicionalmente, ciertos departamentos registran una mayor cantidad de casos de rotación que otros, lo que permite identificar áreas donde podrían fortalecerse las estrategias de retención del talento.

### ¿Qué significa?

Los hallazgos sugieren que las condiciones laborales y los niveles de ingreso pueden estar relacionados con la decisión de un empleado de permanecer o abandonar la organización. Esto representa una oportunidad para que la empresa identifique posibles riesgos de rotación y actúe de manera preventiva.

### ¿Qué recomendaría?

1. Revisar las políticas de compensación y crecimiento profesional.
2. Fortalecer los programas de desarrollo y retención del talento.
3. Analizar periódicamente los indicadores de rotación por departamento.
4. Implementar estrategias de bienestar enfocadas en los grupos con mayor riesgo de abandono.

Estas acciones pueden contribuir a mejorar la estabilidad del talento humano y reducir los costos asociados a la rotación de personal.
""")