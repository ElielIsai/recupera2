"""
Examen Unidad III
Autor: Vasquez Martinez Eliel Isai
Fecha: 05/11/2025
"""

from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)

dispositivos = []  

def leer_datos():
    return dispositivos

def guardar_datos(registros):
    global dispositivos
    dispositivos = registros

def agregar_datos(datos):
    dispositivos.append(datos) 

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route("/agregra_dispositivos", methods=["POST"])
def agregar_dispositivos():

    if request.is_json:
        dicjson = request.get_json(silent=True) or {}
        id         = dicjson.get("id")
        nombre      = dicjson.get("nombre")
        descripcion = dicjson.get("descripcion")
        ip          = dicjson.get("ip")
        mac         = dicjson.get("mac")
        ubicacion   = dicjson.get("ubicacion")
        tipo        = dicjson.get("tipo")
        otros       = dicjson.get("otros")

    if not id:
        return "error: id requerido"

    ver_dis = leer_datos()
    for dic in ver_dis:
        if str(dic.get("id")) == str(id):
            return "error: id repetido"

    datos = {
        "id": id,
        "nombre": nombre,
        "descripcion": descripcion,
        "ip": ip,
        "mac": mac,
        "ubicacion": ubicacion,
        "tipo": tipo,
        "otros": otros,
    }
    agregar_datos(datos)
 
    if request.is_json:
        return 'ok'
    return redirect(url_for("ver_dispositivos"))

@app.route("/ver_dispositivo")
def ver_dispositivo():
    ver_dis = leer_datos()
    return render_template("verdispositivos.html", data=ver_dis)

@app.route('/modificar_dispositivo')
def modificar_dispositivo():
    pass

