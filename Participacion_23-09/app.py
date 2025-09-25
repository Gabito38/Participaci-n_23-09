from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'clave_secreta_segura'

# Simulación de base de datos en memoria
usuarios= {}

@app.route('/')
def home():
    if 'usuario' in session:
        return redirect(url_for('inicio'))
    return redirect(url_for('login'))

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']
        color = request.form['color']
        usuarios[usuario] = {'contrasena': contrasena, 'color': color}
        return redirect(url_for('login'))
    return render_template('registro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario == 'admin' and contrasena == '12345678':
            session['usuario'] = 'admin'
            session['color'] = '#87CEEB'
            return redirect(url_for('inicio'))

        if usuario in usuarios and usuarios[usuario]['contrasena'] == contrasena:
            session['usuario'] = usuario
            session['color'] = usuarios[usuario]['color']
            return redirect(url_for('inicio'))

        error = 'Credenciales inválidas. Intenta de nuevo.'
    return render_template('login.html', error=error)

@app.route('/inicio')
def inicio():
    if 'usuario' not in session:
        return redirect(url_for('login'))

    color = session.get('color')
    if not color or not color.startswith('#'):
        color = '#FFFFFF'  # blanco por defecto

    return render_template('inicio.html', usuario=session['usuario'], color=color)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
