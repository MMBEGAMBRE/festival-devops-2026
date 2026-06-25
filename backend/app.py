from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/festival')
def festival():

    datos = {
        "festival": "Pacific DevOps Music Fest",
        "fecha": "15-08-2026",
        "artistas": [
            "Imagine Dragons",
            "Coldplay",
            "Dua Lipa",
            "The Weeknd"
        ]
    }

    return jsonify(datos)

# NUEVA RUTA
@app.route('/api/saludo')
def saludo():
    return jsonify({
        "mensaje": "Bienvenido al Pacific DevOps Music Fest"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)