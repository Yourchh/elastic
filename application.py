from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__)

# Ruta 1: página principal (renderiza template)
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html"), 200

# Ruta 2: estado de salud
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

# Ruta 3: manejo simple de items (GET lista, POST crear)
_items = []
_next_id = 1

@app.route("/items", methods=["GET", "POST"])
def items():
    global _next_id
    if request.method == "GET":
        return jsonify(_items), 200

    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Campo 'name' requerido"}), 400

    item = {"id": _next_id, "name": name}
    _items.append(item)
    _next_id += 1
    return jsonify(item), 201

# --- Nuevos recursos: clientes, proveedores y productos (misma lógica que /items) ---

_clientes = []
_clientes_next_id = 1

@app.route("/clientes", methods=["GET", "POST"])
def clientes():
    global _clientes_next_id
    if request.method == "GET":
        return jsonify(_clientes), 200

    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Campo 'name' requerido"}), 400

    cliente = {"id": _clientes_next_id, "name": name}
    _clientes.append(cliente)
    _clientes_next_id += 1
    return jsonify(cliente), 201


_proveedores = []
_proveedores_next_id = 1

@app.route("/proveedores", methods=["GET", "POST"])
def proveedores():
    global _proveedores_next_id
    if request.method == "GET":
        return jsonify(_proveedores), 200

    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Campo 'name' requerido"}), 400

    proveedor = {"id": _proveedores_next_id, "name": name}
    _proveedores.append(proveedor)
    _proveedores_next_id += 1
    return jsonify(proveedor), 201


_productos = []
_productos_next_id = 1

@app.route("/productos", methods=["GET", "POST"])
def productos():
    global _productos_next_id
    if request.method == "GET":
        return jsonify(_productos), 200

    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Campo 'name' requerido"}), 400

    producto = {"id": _productos_next_id, "name": name}
    _productos.append(producto)
    _productos_next_id += 1
    return jsonify(producto), 201


# 👇 Esta línea es clave para AWS Elastic Beanstalk
# Gunicorn y el servidor WSGI buscarán esta variable como punto de entrada
application = app

if __name__ == "__main__":
    # Permite definir el puerto por variable de entorno (Elastic Beanstalk usa esto)
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)

