
from flask import Flask, request, jsonify, send_from_directory

from tio import responder, estado_inicial



app = Flask(__name__, static_folder='conectados2', static_url_path='')


@app.route('/')
def inicio():
    return send_from_directory('conectados2', 'conectados.html')



@app.route('/chat', methods=['POST'])
def chat():

    datos = request.get_json(silent=True) or {}

    mensaje = (datos.get('mensaje') or '').strip()

    estado = datos.get('estado') or estado_inicial()

    if not mensaje:
        return jsonify(error='mensaje vacio'), 400

    respuesta, estado = responder(mensaje, estado)

    return jsonify(respuesta=respuesta, estado=estado)


if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=True)
