import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from datetime import datetime
from PIL import Image
import warnings
warnings.filterwarnings('ignore')

# Configuración de la página
st.set_page_config(
    page_title="Salud y Productividad ML",
    page_icon="🏥",
    layout="wide"
)

# Encabezado con solo el logo
logo = Image.open("logo.png")
st.image(logo, width=1000)  # ajusta el ancho como quieras
st.markdown("---")


# Cargar datos
@st.cache_data
def load_data():
    try:
        df = pd.read_csv('diario_salud.csv')
        return df
    except FileNotFoundError:
        st.error("No se encontró el archivo diario_salud.csv")
        return pd.DataFrame()

# Entrenar modelo
@st.cache_resource
def train_model(df):
    if len(df) < 3:
        return None, 0.0
    
    # Preparar features y target
    features = ['horas_sueno', 'pulso_reposo', 'presion_sis', 'presion_dia', 'pasos_prev']
    X = df[features]
    y = df['prod_clase']
    
    # Entrenar modelo
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    # Calcular accuracy
    y_pred = model.predict(X)
    accuracy = accuracy_score(y, y_pred)
    
    return model, accuracy

# Función para calcular tiempo de tareas
def calcular_tiempo_tareas(tareas_texto, prod_clase):
    if not tareas_texto.strip():
        return []
    
    # Tiempos base por tipo de tarea
    tiempos_base = {
        'estudiar': 45, 'reunion': 30, 'gimnasio': 60, 
        'email': 15, 'codigo': 50, 'default': 30
    }
    
    # Factores según productividad
    factores = {'alta': 0.7, 'media': 1.0, 'baja': 1.5}
    factor = factores.get(prod_clase.lower(), 1.0)
    
    tareas = [t.strip() for t in tareas_texto.split(',')]
    resultados = []
    
    for tarea in tareas:
        tiempo_base = 30  # default
        for key, tiempo in tiempos_base.items():
            if key in tarea.lower():
                tiempo_base = tiempo
                break
        
        tiempo_ajustado = int(tiempo_base * factor)
        resultados.append(f"{tarea}: {tiempo_ajustado} min")
    
    return resultados

# Función para generar recomendaciones
def generar_recomendaciones(horas_sueno, pulso_reposo, presion_sis, presion_dia, pasos_prev):
    recomendaciones = []
    
    if horas_sueno < 7:
        recomendaciones.append("😴 **Dormir antes**: Intenta acostarte 30 min antes para mejorar el descanso")
    
    if pulso_reposo > 75:
        recomendaciones.append("🫁 **Respiración profunda**: Haz 5 respiraciones lentas para bajar el pulso")
    
    if presion_sis > 130 or presion_dia > 85:
        recomendaciones.append("💆 **Relajación**: Evita estrés, considera meditación o paseo tranquilo")
    
    if pasos_prev < 6000:
        recomendaciones.append("🚶 **Meta de pasos**: Intenta alcanzar 6,000-8,000 pasos hoy")
    
    if not recomendaciones:
        recomendaciones.append("✅ **Excelente**: Tus métricas están en rango saludable")
    
    return recomendaciones[:3]

# Función para guardar registro
def guardar_registro(fecha, horas_sueno, pulso_reposo, presion_sis, presion_dia, pasos_prev, prod_clase):
    try:
        df = load_data()
        nuevo_registro = pd.DataFrame([{
            'fecha': fecha,
            'horas_sueno': horas_sueno,
            'pulso_reposo': pulso_reposo,
            'presion_sis': presion_sis,
            'presion_dia': presion_dia,
            'pasos_prev': pasos_prev,
            'prod_clase': prod_clase
        }])
        
        df_actualizado = pd.concat([df, nuevo_registro], ignore_index=True)
        df_actualizado.to_csv('diario_salud.csv', index=False)
        return True
    except Exception as e:
        st.error(f"Error al guardar: {e}")
        return False

# Cargar datos y entrenar modelo
df = load_data()
model, accuracy = train_model(df)

# Sidebar
st.sidebar.header("📊 Métricas de Hoy")

with st.sidebar:
    st.markdown("### Ingresa tus métricas:")
    
    horas_sueno = st.slider("😴 Horas de sueño", 4.0, 10.0, 7.0, 0.5)
    pulso_reposo = st.slider("💓 Pulso en reposo", 50, 100, 70, 1)
    presion_sis = st.slider("🩺 Presión sistólica", 90, 160, 120, 5)
    presion_dia = st.slider("🩺 Presión diastólica", 60, 100, 80, 5)
    pasos_prev = st.slider("👟 Pasos ayer", 0, 15000, 8000, 500)
    
    st.markdown("---")
    
    if st.button("🔮 Predecir y Planificar", type="primary", use_container_width=True):
        if model is not None:
            # Predecir productividad
            features = np.array([[horas_sueno, pulso_reposo, presion_sis, presion_dia, pasos_prev]])
            prediccion = model.predict(features)[0]
            
            # Guardar en session state
            st.session_state.prediccion = prediccion
            st.session_state.metricas = {
                'horas_sueno': horas_sueno,
                'pulso_reposo': pulso_reposo,
                'presion_sis': presion_sis,
                'presion_dia': presion_dia,
                'pasos_prev': pasos_prev
            }
            
            # Guardar registro
            # fecha_hoy = datetime.now().strftime("%Y-%m-%d")
            # guardar_registro(fecha_hoy, horas_sueno, pulso_reposo, presion_sis, presion_dia, pasos_prev, prediccion)
            
            st.success("¡Predicción completada!")
        else:
            st.error("El modelo no está entrenado. Necesitas más datos.")

# Contenido principal
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🎯 Predicción de Productividad")
    
    if 'prediccion' in st.session_state:
        # Mostrar predicción
        prod_clase = st.session_state.prediccion
        color_map = {'alta': '🟢', 'media': '🟡', 'baja': '🔴'}
        emoji = color_map.get(prod_clase.lower(), '❓')
        
        st.markdown(f"""
        <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #f0f2f6, #e0e6ed); border-radius: 15px; margin: 1rem 0;">
            <h2 style="margin: 0; color: #1f2937;">{emoji} Productividad: {prod_clase.upper()}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Input de tareas
        st.subheader("📝 Planificación de Tareas")
        tareas_texto = st.text_area(
            "Ingresa tus tareas separadas por comas:",
            placeholder="estudiar, reunion, gimnasio, email, codigo",
            height=100
        )
        
        if tareas_texto:
            tiempos = calcular_tiempo_tareas(tareas_texto, prod_clase)
            if tiempos:
                st.markdown("**⏰ Tiempos estimados:**")
                for tiempo in tiempos:
                    st.markdown(f"- {tiempo}")
        
        # Recomendaciones
        st.subheader("💡 Recomendaciones")
        metricas = st.session_state.metricas
        recomendaciones = generar_recomendaciones(
            metricas['horas_sueno'], metricas['pulso_reposo'], 
            metricas['presion_sis'], metricas['presion_dia'], metricas['pasos_prev']
        )
        
        for rec in recomendaciones:
            st.info(rec)
    
    else:
        st.info("👈 Usa la barra lateral para ingresar tus métricas y predecir tu productividad")

with col2:
    st.header("📈 Estadísticas")
    
    if model is not None:
        st.metric("🎯 Accuracy del Modelo", f"{accuracy:.1%}")
    else:
        st.metric("🎯 Accuracy del Modelo", "N/A")
    
    if len(df) > 0:
        st.metric("📊 Registros Totales", len(df))
        st.metric("📅 Última Actualización", df['fecha'].iloc[-1])

# Histórico
st.markdown("---")
st.header("📋 Histórico de Registros")

if len(df) > 0:
    # Mostrar últimas 10 filas
    df_mostrar = df.tail(10).copy()
    df_mostrar['fecha'] = pd.to_datetime(df_mostrar['fecha']).dt.strftime('%d/%m/%Y')
    
    # Formatear columnas numéricas
    for col in ['horas_sueno', 'pulso_reposo', 'presion_sis', 'presion_dia', 'pasos_prev']:
        df_mostrar[col] = df_mostrar[col].round(1)
    
    st.dataframe(df_mostrar, use_container_width=True)
else:
    st.info("No hay registros históricos disponibles")

# Pie de página
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; font-size: 0.9em; padding: 1rem;'>"
    "Salud y productividad ML por Jaime Castro. Demo educativa. No es consejo médico."
    "</div>", 
    unsafe_allow_html=True
)
