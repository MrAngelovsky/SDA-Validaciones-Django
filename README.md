# API de Autenticación - Django REST Framework

## 📌 Descripción del Proyecto

Este proyecto es una API de autenticación desarrollada con Django y Django REST Framework.

Permite:

- Registro de usuarios
- Inicio de sesión
- Validaciones personalizadas en los campos:
  - Nombre
  - Correo electrónico
  - Contraseña
  - Confirmación de contraseña

---

## 🚀 Tecnologías Utilizadas

- Python 3
- Django 6.0.1
- Django REST Framework 3.16.1
- MySQL / SQLite (según configuración)
- Virtual Environment (venv)

---

## ⚙️ Instalación del Proyecto

### 1️⃣ Clonar el repositorio

git clone <URL_DEL_REPOSITORIO>
cd SDA-Validaciones-Django

---

### 2️⃣ Crear entorno virtual

python -m venv venv

Activar en Windows:

venv\Scripts\activate

---

### 3️⃣ Instalar dependencias

python -m pip install -r requirements.txt

---

### 4️⃣ Crear migraciones

python manage.py makemigrations

---

### 5️⃣ Aplicar migraciones

python manage.py migrate

---

### 6️⃣ Ejecutar servidor

python manage.py runserver

Servidor disponible en:

http://127.0.0.1:8000/

---

# 📌 Endpoints Disponibles

## 🔹 Registro de Usuario

POST /api/register/

### Body (JSON)

{
  "first_name": "Alejandro",
  "email": "alejandro@gmail.com",
  "password": "12345678",
  "confirm_password": "12345678"
}

### Respuesta Exitosa

{
  "message": "Usuario registrado correctamente"
}

### Posibles Errores

- Nombre obligatorio
- Nombre no puede contener solo números
- Correo inválido
- Correo ya registrado
- Contraseña menor a 8 caracteres
- Las contraseñas no coinciden

---

## 🔹 Login de Usuario

POST /api/login/

### Body (JSON)

{
  "email": "alejandro@gmail.com",
  "password": "12345678"
}

### Respuesta Exitosa

{
  "message": "Login exitoso"
}

### Respuesta de Error

{
  "error": "Credenciales inválidas"
}

---

# 📂 Estructura del Proyecto

SDA-Validaciones-Django/
│
├── autenticacion/
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│
├── sda_validaciones/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md

---

# 👨‍💻 Equipo

Desarrollado como práctica académica utilizando Django REST Framework.