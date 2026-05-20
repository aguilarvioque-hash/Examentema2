import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
import base64

st.set_page_config(layout="wide", page_title="Examen Tema 2")

st.title("Componentes multimedia")

st.subheader("Generador de Identidad Corporativa")

def get_image_download_link(img, filename, text):

   buffered = io.BytesIO()

   img.save(buffered, format="PNG")

   img_str = base64.b64encode(buffered.getvalue()).decode()

   href = f'<a href="data:file/png;base64,{img_str}" download="{filename}" style="text-decoration: none; padding: 10px 20px; background-color: #4CAF50; color: white; border-radius: 5px;">{text}</a>'

   return href

col_input, col_preview = st.columns([1, 1], gap="large")

with col_input:

   st.header("Configuración de Credencial")

   nombre = st.text_input("Nombre Completo", placeholder="Ej: JUAN PEREZ")

   cargo = st.text_input("Cargo", placeholder="Ej: Coordinador")

   id_empleado = st.text_input("Número de Empleado", placeholder="Ej: EMP-001")

   color_marca = st.color_picker("Color de la Marca", "#1f4287")

   foto_perfil = st.file_uploader("Subir foto", type=['jpg', 'png', 'jpeg'])

with col_preview:

   st.header("Vista Previa")

   if foto_perfil is not None:

       img_usuario = Image.open(foto_perfil).convert("RGBA")

       carnet = Image.new('RGB', (400, 600), color='white')

       dibujo = ImageDraw.Draw(carnet)

       dibujo.rectangle([0, 0, 400, 150], fill=color_marca)

       img_usuario = img_usuario.resize((180, 180))

       mascara = Image.new('L', (180, 180), 0)

       draw_mask = ImageDraw.Draw(mascara)

       draw_mask.ellipse((0, 0, 180, 180), fill=255)

       carnet.paste(img_usuario, (110, 60), mascara)

       fuente_nombre = ImageFont.load_default()

       fuente_datos = ImageFont.load_default()

       dibujo.text((200, 300), nombre.upper() if nombre else "NOMBRE", fill="black", font=fuente_nombre, anchor="ms")

       dibujo.text((200, 340), cargo if cargo else "Cargo", fill="gray", font=fuente_datos, anchor="ms")

       dibujo.text((200, 380), f"ID: {id_empleado}" if id_empleado else "ID: 000", fill="black", font=fuente_datos, anchor="ms")


       st.image(carnet, caption="Vista Previa de la Credencial", width=350)

       st.markdown("<br>", unsafe_allow_html=True)

       nombre_archivo = f"credencial_{nombre.replace(' ', '_') if nombre else 'empleado'}.png"

       st.markdown(get_image_download_link(carnet, nombre_archivo, "⬇️ Descargar Credencial (PNG)"), unsafe_allow_html=True)

   else:

       st.info("Suba una imagen para generar la vista previa.")