from flask import Flask, render_template, jsonify, request
from geopy.geocoders import Nominatim
import requests
import json
import os

app = Flask(__name__)

# Configurar el geocoder
geolocator = Nominatim(user_agent="parques_dolores_app")

def cargar_parques_locales():
    """Carga parques desde el archivo JSON local"""
    try:
        ruta_json = os.path.join(os.path.dirname(__file__), 'parques_locales.json')
        with open(ruta_json, 'r', encoding='utf-8') as f:
            datos = json.load(f)
            return datos.get('parques', [])
    except FileNotFoundError:
        print("Archivo parques_locales.json no encontrado")
        return []
    except json.JSONDecodeError:
        print("Error al leer el archivo JSON")
        return []

def buscar_parques_openstreetmap():
    """Busca parques en OpenStreetMap"""
    location = geolocator.geocode("Dolores Hidalgo, Guanajuato, México")
    
    if not location:
        return []
    
    lat, lon = location.latitude, location.longitude
    
    overpass_url = "http://overpass-api.de/api/interpreter"
    overpass_query = f"""
    [out:json];
    (
      node["leisure"="park"](around:5000,{lat},{lon});
      way["leisure"="park"](around:5000,{lat},{lon});
      node["leisure"="playground"](around:5000,{lat},{lon});
      way["leisure"="playground"](around:5000,{lat},{lon});
      node["leisure"="sports_centre"](around:5000,{lat},{lon});
      way["leisure"="sports_centre"](around:5000,{lat},{lon});
    );
    out center;
    """
    
    try:
        response = requests.get(overpass_url, params={'data': overpass_query}, timeout=10)
        data = response.json()
        
        parques = []
        for element in data.get('elements', []):
            tags = element.get('tags', {})
            
            if 'lat' in element and 'lon' in element:
                lat_parque = element['lat']
                lon_parque = element['lon']
            elif 'center' in element:
                lat_parque = element['center']['lat']
                lon_parque = element['center']['lon']
            else:
                continue
            
            parque = {
                'nombre': tags.get('name', 'Sin nombre'),
                'tipo': tags.get('leisure', 'Desconocido'),
                'lat': lat_parque,
                'lon': lon_parque,
                'descripcion': tags.get('description', ''),
                'direccion': tags.get('addr:street', '')
            }
            parques.append(parque)
        
        return parques
    except Exception as e:
        print(f"Error al consultar OpenStreetMap: {e}")
        return []

def combinar_parques():
    """Combina parques locales y de OpenStreetMap"""
    parques_locales = cargar_parques_locales()
    parques_osm = buscar_parques_openstreetmap()
    
    # Combinar ambas listas (locales tienen prioridad)
    todos_parques = parques_locales + parques_osm
    
    # Opcional: eliminar duplicados por nombre
    parques_unicos = []
    nombres_vistos = set()
    
    for parque in todos_parques:
        nombre = parque['nombre'].lower()
        if nombre not in nombres_vistos and nombre != 'sin nombre':
            parques_unicos.append(parque)
            nombres_vistos.add(nombre)
    
    return parques_unicos

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/parques')
def obtener_parques():
    parques = combinar_parques()
    return jsonify(parques)

@app.route('/api/geocode')
def geocode():
    direccion = request.args.get('direccion', '')
    if direccion:
        location = geolocator.geocode(f"{direccion}, Dolores Hidalgo, Guanajuato")
        if location:
            return jsonify({
                'lat': location.latitude,
                'lon': location.longitude,
                'direccion': location.address
            })
    return jsonify({'error': 'No se encontró la dirección'}), 404

if __name__ == '__main__':
    app.run(debug=True)