# 🏥 Salud y Productividad ML

Una aplicación de Streamlit que utiliza Machine Learning para predecir tu nivel de productividad basándose en métricas de salud y bienestar.

## 🚀 Características

- **Predicción de Productividad**: Utiliza Random Forest para clasificar tu productividad en ALTA, MEDIA o BAJA
- **Planificación Inteligente**: Ajusta automáticamente los tiempos de tareas según tu nivel de productividad
- **Recomendaciones Personalizadas**: Consejos de salud basados en tus métricas actuales
- **Seguimiento Histórico**: Mantiene un registro de todas tus métricas y predicciones
- **Interfaz Intuitiva**: UI minimalista y fácil de usar con Streamlit

## 📋 Requisitos

- Python 3.7+
- pip (gestor de paquetes de Python)

## 🛠️ Instalación

1. **Clona o descarga este proyecto**
2. **Navega al directorio del proyecto**:
   ```bash
   cd salud-productividad-ml2
   ```
3. **Instala las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Ejecución

Para ejecutar la aplicación:

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador web en `http://localhost:8501`

## 📊 Cómo Usar

1. **Ingresa tus métricas** en la barra lateral:
   - Horas de sueño
   - Pulso en reposo
   - Presión sistólica y diastólica
   - Pasos del día anterior

2. **Haz clic en "Predecir y Planificar"** para obtener tu nivel de productividad

3. **Planifica tus tareas** ingresándolas separadas por comas

4. **Revisa las recomendaciones** personalizadas según tus métricas

5. **Consulta el histórico** de tus registros anteriores

## 🔧 Funcionalidades Técnicas

- **Modelo ML**: Random Forest Classifier entrenado con tus datos
- **Features**: 5 métricas de salud para predecir productividad
- **Persistencia**: Guarda automáticamente cada predicción en CSV
- **Caching**: Optimización de rendimiento con Streamlit

## 📁 Estructura del Proyecto

```
salud-productividad-ml2/
├── app.py                 # Aplicación principal de Streamlit
├── diario_salud.csv      # Base de datos de métricas
├── requirements.txt      # Dependencias de Python
└── README.md            # Este archivo
```

## ⚠️ Importante

**Esta es una demo educativa. No constituye consejo médico profesional.**

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request para sugerencias o mejoras.

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.
