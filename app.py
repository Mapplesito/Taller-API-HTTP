
from flask import Flask, request, jsonify

app = Flask(__name__)

# Lista de productos en memoria
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 2500000},
    {"id": 2, "nombre": "Mouse", "precio": 50000},
    {"id": 3, "nombre": "Teclado", "precio": 120000}
]


# GET: Consultar todos los productos
@app.route("/productos", methods=["GET"])
def obtener_productos():
    return jsonify(productos), 200


# GET: Consultar un producto por ID
@app.route("/productos/<int:id>", methods=["GET"])
def obtener_producto(id):
    for producto in productos:
        if producto["id"] == id:
            return jsonify(producto), 200

    return jsonify({"error": "Producto no encontrado"}), 404


# POST: Crear un producto
@app.route("/productos", methods=["POST"])
def crear_producto():
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "Debes enviar datos en formato JSON"}), 400

    nombre = datos.get("nombre")
    precio = datos.get("precio")

    if not isinstance(nombre, str) or not nombre.strip():
        return jsonify({"error": "El nombre es obligatorio"}), 400

    if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
        return jsonify({"error": "El precio debe ser mayor que cero"}), 400

    nuevo_id = max([p["id"] for p in productos], default=0) + 1

    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nombre.strip(),
        "precio": precio
    }

    productos.append(nuevo_producto)

    return jsonify({
        "mensaje": "Producto creado correctamente",
        "producto": nuevo_producto
    }), 201


# PUT: Actualizar un producto
@app.route("/productos/<int:id>", methods=["PUT"])
def actualizar_producto(id):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "Debes enviar datos en formato JSON"}), 400

    for producto in productos:
        if producto["id"] == id:

            if not datos:
                return jsonify({"error": "No enviaste datos para actualizar"}), 400

            if "nombre" in datos:
                if not isinstance(datos["nombre"], str) or not datos["nombre"].strip():
                    return jsonify({"error": "El nombre no es válido"}), 400
                producto["nombre"] = datos["nombre"].strip()

            if "precio" in datos:
                precio = datos["precio"]
                if isinstance(precio, bool) or not isinstance(precio, (int, float)) or precio <= 0:
                    return jsonify({"error": "El precio debe ser mayor que cero"}), 400
                producto["precio"] = precio

            return jsonify({
                "mensaje": "Producto actualizado correctamente",
                "producto": producto
            }), 200

    return jsonify({"error": "Producto no encontrado"}), 404


# DELETE: Eliminar un producto
@app.route("/productos/<int:id>", methods=["DELETE"])
def eliminar_producto(id):
    for producto in productos:
        if producto["id"] == id:
            productos.remove(producto)

            return jsonify({
                "mensaje": "Producto eliminado correctamente",
                "producto": producto
            }), 200

    return jsonify({"error": "Producto no encontrado"}), 404


# Iniciar servidor en el puerto 5000
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
