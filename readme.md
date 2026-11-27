# Taller – Creación de API desde Cero

## Gestión de Productos API

API REST desarrollada con **Python y Flask** como parte del taller de creación de API desde cero. El proyecto permite gestionar productos mediante los principales métodos HTTP: GET, POST, PUT y DELETE.

## 1. Objetivo del proyecto

Desarrollar una API básica que permita recibir información, procesar datos y exponer diferentes endpoints para consultar, crear, actualizar y eliminar registros.

## 2. Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar el backend.
- **Flask:** framework utilizado para crear la API y configurar el servidor.
- **JSON:** formato utilizado para intercambiar información entre el cliente y el servidor.
- **Postman:** herramienta utilizada para probar los endpoints.
- **HTTP:** protocolo de comunicación utilizado para las solicitudes.

## 3. Estructura del proyecto

```text
Taller-API-HTTP/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── venv/
```

## 4. Características principales

La API permite realizar las siguientes operaciones:

- Consultar todos los productos.
- Buscar un producto mediante su ID.
- Registrar nuevos productos.
- Actualizar el nombre y el precio de un producto.
- Eliminar productos existentes.
- Validar los datos recibidos.
- Manejar errores cuando un producto no existe o los datos enviados son incorrectos.

## 5. Estructura de los datos

Cada producto contiene los siguientes atributos:

| Atributo | Descripción |
|---|---|
| id | Identificador único del producto |
| nombre | Nombre del producto |
| precio | Precio del producto |

Ejemplo:

```json
{
    "id": 1,
    "nombre": "Laptop",
    "precio": 2500000
}
```

Los datos se almacenan en una lista de Python en memoria. No se utiliza una base de datos.

## 6. Endpoints de la API

El servidor se ejecuta localmente en el puerto **5000**.

Dirección base:

```text
http://127.0.0.1:5000
```

### GET – Consultar todos los productos

```http
GET /productos
```

Retorna la lista completa de productos en formato JSON.

### GET – Consultar un producto por ID

```http
GET /productos/1
```

Busca y retorna un producto específico mediante su identificador.

Si el producto no existe, retorna el código HTTP 404.

### POST – Crear un producto

```http
POST /productos
```

Permite registrar un nuevo producto enviando información en formato JSON.

Ejemplo del cuerpo de la solicitud:

```json
{
    "nombre": "Monitor",
    "precio": 850000
}
```

La API genera automáticamente un ID y agrega el producto a la lista.

Retorna el código HTTP 201 cuando la creación es exitosa.

### PUT – Actualizar un producto

```http
PUT /productos/4
```

Permite modificar los datos de un producto existente mediante su ID.

Ejemplo:

```json
{
    "nombre": "Monitor Gamer",
    "precio": 1200000
}
```

Retorna el producto actualizado cuando la operación es exitosa.

### DELETE – Eliminar un producto

```http
DELETE /productos/4
```

Permite eliminar un producto mediante su identificador.

Retorna un mensaje de confirmación cuando la eliminación se realiza correctamente.

## 7. Códigos de respuesta HTTP

| Código | Descripción |
|---|---|
| 200 | Solicitud procesada correctamente |
| 201 | Producto creado correctamente |
| 400 | Datos incorrectos o solicitud inválida |
| 404 | Producto no encontrado |

## 8. Instalación y ejecución

### Requisitos previos

- Python 3 instalado.
- Visual Studio Code (recomendado).
- PowerShell o una terminal compatible.
- Postman para realizar las pruebas.

### Paso 1. Descargar o clonar el proyecto

```bash
git clone URL_DEL_REPOSITORIO
```

Entrar a la carpeta:

```bash
cd Taller-API-HTTP
```

### Paso 2. Crear el entorno virtual

```bash
python -m venv venv
```

### Paso 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Paso 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Paso 5. Ejecutar la aplicación

```bash
python app.py
```

El servidor estará disponible en:

```text
http://127.0.0.1:5000
```

## 9. Pruebas con Postman

Se utilizó Postman para comprobar el funcionamiento de los endpoints mediante solicitudes HTTP.

Las pruebas realizadas fueron:

1. GET: consultar todos los productos.
2. GET: consultar un producto específico por ID.
3. POST: registrar un producto nuevo.
4. PUT: modificar un producto existente.
5. DELETE: eliminar un producto.

Todas las operaciones fueron probadas utilizando respuestas JSON.

## 10. Consideraciones

- La información se almacena en memoria mediante una lista de Python.
- No se utiliza una base de datos.
- Los productos agregados se pierden al reiniciar el servidor.
- La aplicación utiliza el servidor de desarrollo de Flask.
- El proyecto está diseñado con fines académicos y de aprendizaje.

## 11. Conclusión

El desarrollo de este proyecto permitió comprender los fundamentos de la creación de una API REST utilizando Python y Flask.

Se implementaron los métodos HTTP GET, POST, PUT y DELETE, permitiendo realizar operaciones CRUD sobre una lista de productos.

Además, se practicó el intercambio de información mediante JSON, la validación de datos, el manejo de respuestas HTTP y las pruebas de endpoints utilizando Postman.

## Autor

Desarrollado como actividad académica para el taller de creación de API desde cero.

**Proyecto:** Gestión de Productos API  
**Lenguaje:** Python  
**Framework:** Flask  
**Puerto:** 5000
