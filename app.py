from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        #obtiene los datos
        nombre = request.form.get('nombre')
        edad = int(request.form.get('edad'))
        cantidad_tarros = int(request.form.get('cantidad'))

        precio_tarro = 9000
        total_sin_descuento = precio_tarro * cantidad_tarros

        #descuentos
        if 18 <= edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        else:
            descuento = 0

        descuento_aplicado = total_sin_descuento * descuento
        total_con_descuento = total_sin_descuento - descuento_aplicado

        resultado = {
            'nombre': nombre,
            'total_sin_descuento': total_sin_descuento,
            'descuento': descuento_aplicado,
            'total_con_descuento': total_con_descuento
        }

    return render_template('ejercicio1.html', resultado=resultado)

#usuarios para el ejercicio 2
usuarios = {
    "juan": {"password": "admin", "rol": "administrador"},
    "pepe": {"password": "user", "rol": "usuario"}
}

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None
    tipo_mensaje = None

    if request.method == 'POST':
        usuario = request.form.get('usuario')
        password = request.form.get('password')

        #verifica el usuario
        if usuario in usuarios and usuarios[usuario]['password'] == password:
            rol = usuarios[usuario]['rol']
            mensaje = f"Bienvenido {rol} {usuario}"
            tipo_mensaje = "success"
        else:
            mensaje = "usuario o contraseña incorrectos"
            tipo_mensaje = "error"

    return render_template('ejercicio2.html', mensaje=mensaje, tipo_mensaje=tipo_mensaje)

if __name__ == '__main__':
    app.run(debug=True)