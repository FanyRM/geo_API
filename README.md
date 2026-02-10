# 🌳 Parques Dolores Hidalgo

Una aplicación web interactiva para explorar parques y centros recreativos en Dolores Hidalgo, Guanajuato, México. Utiliza Flask como backend y la API de OpenStreetMap (Nominatim) para geolocalización.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Tabla de Contenidos

- [Características](#características)
- [Tecnologías Utilizadas](#tecnologías-utilizadas)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Configuración](#configuración)
- [API Endpoints](#api-endpoints)
- [Personalización](#personalización)
- [Contribuir](#contribuir)
- [Licencia](#licencia)

## ✨ Características

- 🗺️ **Mapa interactivo** con Leaflet.js mostrando parques y centros recreativos
- 📍 **Geolocalización en tiempo real** - Visualiza tu ubicación actual en el mapa
- 🔍 **Búsqueda automática** de parques desde OpenStreetMap usando Overpass API
- 🎨 **Diseño moderno y responsivo** con paleta de colores turquesa
- 📱 **Compatible con dispositivos móviles** - Funciona en smartphones y tablets
- 🌐 **Información turística** sobre Dolores Hidalgo
- 💾 **Opción de parques personalizados** mediante archivo JSON local
- 🎯 **Marcadores diferenciados** para ubicación personal y parques

## 🛠️ Tecnologías Utilizadas

### Backend
- **Flask 3.0.0** - Framework web de Python
- **Geopy 2.4.1** - Cliente de geocodificación para Python
- **Requests 2.31.0** - Librería HTTP para consultas a APIs

### Frontend
- **HTML5 & CSS3** - Estructura y estilos
- **JavaScript (Vanilla)** - Lógica del cliente
- **Leaflet.js 1.9.4** - Librería de mapas interactivos
- **OpenStreetMap** - Proveedor de mapas y datos geográficos
- **Google Fonts (Poppins)** - Tipografía moderna

### APIs Externas
- **Nominatim** - Servicio de geocodificación de OpenStreetMap
- **Overpass API** - Consulta de datos de OpenStreetMap

## 📦 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **Python 3.8 o superior** - [Descargar Python](https://www.python.org/downloads/)
- **pip** - Gestor de paquetes de Python (incluido con Python)
- **Navegador web moderno** (Chrome, Firefox, Safari, Edge)
- **Conexión a Internet** - Para cargar mapas y datos de OpenStreetMap

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
# Si tienes git instalado
git clone https://github.com/tu-usuario/parques-dolores.git
cd parques-dolores

# O descarga el ZIP y descomprímelo
```

### 2. Crear un entorno virtual (Recomendado)

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

El archivo `requirements.txt` contiene:
```
Flask==3.0.0
requests==2.31.0
geopy==2.4.1
```

### 4. Verificar la instalación

```bash
python app.py
```

Si todo está correcto, deberías ver:
```
 * Running on http://127.0.0.1:5000
 * Restarting with stat
 * Debugger is active!
```

## 💻 Uso

### Iniciar la aplicación

1. Abre una terminal en la carpeta del proyecto
2. Activa el entorno virtual (si lo creaste)
3. Ejecuta:

```bash
python app.py
```

4. Abre tu navegador y visita: **http://localhost:5000**

### Funcionalidades principales

#### 🗺️ Explorar el mapa
- Al cargar la página, se mostrará un mapa centrado en Dolores Hidalgo
- Los parques encontrados aparecerán con marcadores turquesa
- Haz clic en cualquier marcador para ver información del lugar

#### 📍 Ver tu ubicación
1. Haz clic en el botón **"Ver mi ubicación actual"**
2. Autoriza el acceso a tu ubicación en el navegador
3. Tu posición aparecerá con un punto azul pulsante
4. El mapa se centrará automáticamente en tu ubicación

#### 🎯 Navegar entre parques
- En el panel lateral, verás la lista de parques encontrados
- Haz clic en cualquier parque de la lista para:
  - Centrar el mapa en ese parque
  - Abrir su información en un popup
  - Resaltar temporalmente el parque

## 📁 Estructura del Proyecto

```
parques-dolores/
│
├── app.py                      # Aplicación principal Flask
├── requirements.txt            # Dependencias del proyecto
├── README.md                   # Este archivo
│
├── templates/
│   └── index.html             # Plantilla HTML principal
│
├── static/
│   └── style.css              # Estilos CSS
│
└── parques_locales.json       # (Opcional) Parques personalizados
```

### Descripción de archivos clave

#### `app.py`
Contiene la lógica del servidor:
- Rutas de Flask (`/`, `/api/parques`, `/api/geocode`)
- Función `buscar_parques_dolores()` - Consulta a Overpass API
- Configuración del servidor web

#### `templates/index.html`
Interfaz de usuario:
- Sección Hero con imagen de fondo
- Información sobre Dolores Hidalgo
- Mapa interactivo con Leaflet.js
- Lista de parques encontrados

#### `static/style.css`
Diseño visual:
- Paleta de colores turquesa
- Animaciones y transiciones
- Diseño responsivo (móvil y escritorio)

## ⚙️ Configuración

### Modificar el radio de búsqueda

En `app.py`, línea ~31, cambia el valor `5000` (metros):

```python
node["leisure"="park"](around:5000,{lat},{lon});
```

Ejemplo para 10km:
```python
node["leisure"="park"](around:10000,{lat},{lon});
```

### Agregar tipos de lugares adicionales

En `app.py`, agrega más categorías en la query de Overpass:

```python
node["amenity"="playground"](around:5000,{lat},{lon});
way["amenity"="playground"](around:5000,{lat},{lon});
node["tourism"="viewpoint"](around:5000,{lat},{lon});
```

### Cambiar la ciudad

Modifica en `app.py`, línea ~21:

```python
location = geolocator.geocode("Tu Ciudad, Estado, México")
```

Y en `templates/index.html`, línea ~145 (coordenadas del mapa):

```javascript
const mapa = L.map('mapa').setView([LAT, LON], 13);
```

## 🔌 API Endpoints

La aplicación expone los siguientes endpoints:

### `GET /`
- **Descripción:** Página principal de la aplicación
- **Retorna:** HTML de la interfaz

### `GET /api/parques`
- **Descripción:** Obtiene la lista de parques
- **Retorna:** JSON con array de parques
- **Ejemplo de respuesta:**
```json
[
  {
    "nombre": "Parque Central",
    "tipo": "park",
    "lat": 21.1561,
    "lon": -100.9314,
    "descripcion": "",
    "direccion": "Centro"
  }
]
```

### `GET /api/geocode?direccion=<direccion>`
- **Descripción:** Geocodifica una dirección
- **Parámetros:** `direccion` (string)
- **Retorna:** JSON con coordenadas
- **Ejemplo:**
```bash
GET /api/geocode?direccion=Independencia
```
```json
{
  "lat": 21.1570,
  "lon": -100.9320,
  "direccion": "Calle Independencia, Dolores Hidalgo..."
}
```

## 🎨 Personalización

### Agregar parques manualmente

Crea un archivo `parques_locales.json`:

```json
{
  "parques": [
    {
      "nombre": "Mi Parque Favorito",
      "tipo": "Parque",
      "lat": 21.1561,
      "lon": -100.9314,
      "descripcion": "Un hermoso parque local",
      "direccion": "Calle Principal 123"
    }
  ]
}
```

Luego modifica `app.py` para incluir estos datos (ver Opción 2 en la conversación anterior).

### Cambiar la paleta de colores

En `static/style.css`, modifica las variables CSS:

```css
:root {
    --turquesa-oscuro: #0d9488;
    --turquesa: #14b8a6;
    --turquesa-claro: #5eead4;
    --turquesa-muy-claro: #ccfbf1;
}
```

### Cambiar la imagen Hero

En `templates/index.html`, línea ~20:

```css
background-image: url('TU_URL_DE_IMAGEN');
```

## 🐛 Solución de Problemas

### Error: "No module named 'flask'"
**Solución:** Instala las dependencias
```bash
pip install -r requirements.txt
```

### El mapa no se muestra
**Solución:** Verifica tu conexión a Internet (Leaflet necesita descargar tiles)

### No aparecen parques
**Posibles causas:**
- OpenStreetMap no tiene datos de tu zona
- Error de conexión con Overpass API
- La búsqueda está muy restringida

**Solución:** Aumenta el radio de búsqueda o agrega parques manualmente

### Error de geolocalización
**Solución:** 
- Usa HTTPS (algunos navegadores lo requieren)
- Verifica permisos del navegador
- Prueba en otro navegador
