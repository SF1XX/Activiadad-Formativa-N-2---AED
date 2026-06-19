import streamlit as st
import pandas as pd

# implementación de CSS para darle un poco más de estilo
st.markdown("""
    <style>
    /* Fondo principal con patrón de cuadrícula oscura */
    .stApp {
        background-color: #1a1a1a;
        background-image: 
            linear-gradient(#2b2b2b 1px, transparent 1px), 
            linear-gradient(90deg, #2b2b2b 1px, transparent 1px);
        background-size: 30px 30px;
    }
    
    /* Contenedor del formulario (Tarjeta central) */
    [data-testid="stForm"] {
        background-color: #333333;
        border-radius: 15px;
        padding: 30px;
        border: none;
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.5);
    }

    /* Estilo para los inputs y selectores */
    .stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #222222 !important;
        color: white !important;
        border: 1px solid #444444 !important;
        border-radius: 8px !important;
    }

    /* Estilo del botón de enviar */
    [data-testid="baseButton-secondaryFormSubmit"] {
        background-color: #1a1a1a;
        color: white;
        border: 1px solid #555555;
        border-radius: 8px;
        width: 100%;
        margin-top: 15px;
    }
    
    [data-testid="baseButton-secondaryFormSubmit"]:hover {
        border-color: #ffffff;
        color: #ffffff;
    }
    </style>
""", unsafe_allow_html=True)

# Título de la aplicación
st.title("🐾 HuellaÚnica - Registro de Productos/Servicios")

# Inicializar la lista de registros en la sesión para guardar los datos
if 'registros' not in st.session_state:
    st.session_state.registros = []

# Crear el formulario de ingreso
with st.form("formulario_producto", clear_on_submit=True):
    st.subheader("Ingresar nuevo registro")
    
    # Campos del registro
    id_articulo = st.text_input("ID Articulo")
    nombre_producto = st.text_input("Nombre Producto")
    especie_destino = st.text_input("Especie Destino")
    requiere_personalizacion = st.checkbox("Requiere Personalizacion")
    precio = st.number_input("Precio", min_value=0.0, format="%.2f")
    
    # Botón para enviar el formulario
    submit = st.form_submit_button("Guardar Registro")
    
    # Acción al presionar el botón
    if submit:
        if id_articulo: # Verifica que la clave no esté vacía
            nuevo_registro = {
                "ID Articulo": id_articulo,
                "Nombre Producto": nombre_producto,
                "Especie Destino": especie_destino,
                "Requiere Personalizacion": requiere_personalizacion,
                "Precio": precio
            }
            st.session_state.registros.append(nuevo_registro)
            st.success("¡Registro guardado correctamente!")
        else:
            st.error("El campo ID_Articulo es obligatorio.")

# Mostrar la tabla de datos si hay registros guardados
if st.session_state.registros:
    st.divider()
    st.subheader("Base de Datos: Producto/Servicio")
    
    # Convertir los datos a un DataFrame de Pandas para visualizarlos como tabla
    df = pd.DataFrame(st.session_state.registros)
    df["Precio"] = df["Precio"].apply(lambda x: f"${float(x):.2f}")
    st.dataframe(df, use_container_width=True)