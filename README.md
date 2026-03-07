# API de Autenticación y Frontend - Django REST Framework

## 📌 Descripción del Proyecto

Este proyecto es una aplicación completa de autenticación que incluye un backend en Django REST Framework y un frontend nativo con Django Templates y Vanilla JS.

Permite:

- Registro de usuarios con validaciones nativas de HTML5 y backend.
- Inicio de sesión seguro con protección contra fuerza bruta y hashing de contraseñas.
- Validaciones personalizadas en los campos:
  - Nombre
  - Correo electrónico (único)
  - Contraseña (min. 8 caracteres)
  - Confirmación de contraseña (coincidencia)
- Mitigación de riesgos de seguridad (SQL Injection, XSS, enumeración de usuarios).

---

## 🚀 Tecnologías Utilizadas

- Python 3
- Django 6.0.1
- Django REST Framework 3.16.1
- HTML5, CSS y Vanilla JS (Frontend)
- MySQL / SQLite (según configuración)
- Virtual Environment (venv)

---

## ⚙️ Instalación del Proyecto

### 1️⃣ Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd SDA-Validaciones-Django
```

---

### 2️⃣ Crear entorno virtual

```bash
python -m venv venv
```

Activar en Windows:

```bash
venv\Scripts\activate
```

Activar en MacOS/Linux:
```bash
source venv/bin/activate
```

---

### 3️⃣ Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

---

### 4️⃣ Crear e Aplicar Migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5️⃣ Ejecutar servidor

```bash
python manage.py runserver
```

Servidor disponible en:
http://127.0.0.1:8000/

---

# 🖥️ Rutas del Frontend (Interfaz de Usuario)

Se han implementado vistas manejadas por plantillas de Django para interactuar fácilmente con la API desde el navegador.

- **Login**: `http://127.0.0.1:8000/login/` (o ruta raíz `/`)
- **Registro**: `http://127.0.0.1:8000/register/`
- **Bienvenida**: `http://127.0.0.1:8000/welcome/` (Accesible tras login exitoso)

*Nota: Los formularios de registro y login usan \`fetch\` (Vanilla JS) para interactuar con la API RESTful de manera asíncrona sin recargar la página, previniendo ataques XSS al renderizar los mensajes de error.*

---

# 📌 Endpoints de la API

## 🔹 Registro de Usuario

`POST /api/register/`

### Body (JSON)

```json
{
  "name": "Alejandro",
  "email": "alejandro@gmail.com",
  "password": "passwordSegura123",
  "confirm_password": "passwordSegura123"
}
```

### Respuesta Exitosa (200 OK)

```json
{
  "message": "Usuario registrado correctamente"
}
```

### Posibles Errores (400 Bad Request)

- Nombre obligatorio
- Nombre no puede contener solo números
- Correo inválido o ya registrado
- Contraseña menor a 8 caracteres
- Las contraseñas no coinciden

---

## 🔹 Login de Usuario

`POST /api/login/`

### Body (JSON)

```json
{
  "email": "alejandro@gmail.com",
  "password": "passwordSegura123"
}
```

### Respuesta Exitosa (200 OK)

```json
{
  "message": "Login exitoso",
  "name": "Alejandro"
}
```

### Respuestas de Error

- **Credenciales incorrectas (400 Bad Request):**
  ```json
  {
    "error": "Credenciales incorrectas"
  }
  ```
  *(Mensaje unificado para evitar ataques de enumeración de usuarios).*

- **Demasiados Intentos (429 Too Many Requests):**
  ```json
  {
    "error": "Demasiados intentos fallidos. Intente más tarde."
  }
  ```
  *(Protección activa contra fuerza bruta: bloquea peticiones después de 5 intentos fallidos).*

---

# 📂 Estructura del Proyecto

```text
SDA-Validaciones-Django/
│
├── autenticacion/
│   ├── frontend_views.py  # Vistas HTML
│   ├── serializers.py     # Hashing y validación
│   ├── views.py           # API Endpoints & Seguridad
│   ├── urls.py
│   └── templates/
│       └── autenticacion/
│           ├── base.html
│           ├── register.html
│           ├── login.html
│           └── welcome.html
│
├── sda_validaciones/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

# 👨‍💻 Equipo

Desarrollado como práctica académica utilizando Django REST Framework, incorporando mejores prácticas de seguridad en APIs y comunicación asíncrona en el frontend.