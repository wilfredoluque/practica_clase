from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'CAMBIA_ESTA_CLAVE_POR_ALGO_SECRETO'

@app.route('/')
def raiz():
    return redirect(url_for('inicio'))

@app.route('/inicio')
def inicio():
    if 'usuario' in session:
        return redirect(url_for('bienvenida'))
    mensaje = session.pop('mensaje', None)
    return render_template('login.html', mensaje=mensaje)

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        usuario = request.form['usuario'].strip()
        clave = request.form['clave']
        color = request.form['color']
        usuarios = session.get('usuarios', {})
        if usuario in usuarios:
            session['mensaje'] = 'Usuario ya existe'
            return redirect(url_for('registro'))
        usuarios[usuario] = {'clave': clave, 'color': color}
        session['usuarios'] = usuarios
        session['mensaje'] = 'Registro correcto. Inicia sesión.'
        return redirect(url_for('inicio'))
    return render_template('registro.html')

@app.route('/login', methods=['POST'])
def login():
    usuario = request.form['usuario'].strip()
    clave = request.form['clave']
    # caso admin
    if usuario == 'admin' and clave == '12345678':
        session['usuario'] = usuario
        session['fondo'] = '#87CEEB'   # azul cielo
        return redirect(url_for('bienvenida'))
    # usuarios registrados (almacenados en session['usuarios'])
    usuarios = session.get('usuarios', {})
    if usuario in usuarios and usuarios[usuario]['clave'] == clave:
        session['usuario'] = usuario
        session['fondo'] = usuarios[usuario]['color']
        return redirect(url_for('bienvenida'))
    session['mensaje'] = 'Credenciales inválidas'
    return redirect(url_for('inicio'))

@app.route('/bienvenida')
def bienvenida():
    if 'usuario' not in session:
        return redirect(url_for('inicio'))
    usuario = session['usuario']
    fondo = session.get('fondo', '#FFFFFF')
    return render_template('bienvenida.html', usuario=usuario, fondo=fondo)

@app.route('/logout')
def logout():
    session.pop('usuario', None)
    session.pop('fondo', None)
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True)
