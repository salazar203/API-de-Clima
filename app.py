from flask import Flask, request, jsonify
import requests

app=Flask(__name__)

API_URL="https://wttr.in/{}?format=j1"

@app.route('/')
def home():
    return jsonify({
        'mensaje': 'API de Clima',
        'uso': '/clima?ciudad=NombreCiudad',
        'ejemplo': '/clima?ciudad=Medellin'
    })

@app.route('/clima', methods=['GET'])
def obtener_clima():
    ciudad = request.args.get('ciudad')
    
    if not ciudad:
        return jsonify({'error': 'Debes proporcionar una ciudad'}), 400
    
    try:
        response=requests.get(API_URL.format(ciudad))
        
        if response.status_code != 200:
            return jsonify({'error': 'Ciudad no encontrada'}), 404
        
        data=response.json()
        
        clima_actual=data['current_condition'][0]
        
        resultado={
            'ciudad': ciudad,
            'temperatura_celsius': clima_actual['temp_C'],
            'sensacion_termica': clima_actual['FeelsLikeC'],
            'descripcion': clima_actual['weatherDesc'][0]['value'],
            'humedad': clima_actual['humidity'],
            'viento_kmh': clima_actual['windspeedKmph'],
            'presion': clima_actual['pressure'],
            'visibilidad_km': clima_actual['visibility']
        }
        
        return jsonify(resultado),200
    
    except Exception as e:
        return jsonify({'error': f'Error al obtener clima: {str(e)}'}), 500

@app.route('/clima/<ciudad>', methods=['GET'])
def obtener_clima_path(ciudad):
    
    try:
        response=requests.get(API_URL.format(ciudad))
        
        if response.status_code != 200:
            return jsonify({'error': 'Ciudad no encontrada'}), 404
        
        data=response.json()
        clima_actual=data['current_condition'][0]
        
        resultado={
            'ciudad': ciudad,
            'temperatura_celsius': clima_actual['temp_C'],
            'descripcion': clima_actual['weatherDesc'][0]['value'],
            'humedad': clima_actual['humidity']
        }
        
        return jsonify(resultado),200
    
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__== '__main__':
    app.run(debug=True)