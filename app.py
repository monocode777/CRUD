# ===== CRUD SÚPER SIMPLE - SOLO NOMBRES =====
# Guarda este archivo como: app.py

from flask import Flask, request, redirect, flash, get_flashed_messages

app = Flask(__name__)
app.secret_key = 'abc123'


nombres = ["Juan Pérez", "María García", "Carlos López", "Ana Martínez"]

def pagina_html(titulo, contenido):
    """Función para generar HTML completo"""
    mensajes = ""
    for categoria, mensaje in get_flashed_messages(with_categories=True):
        color = "green" if categoria == "success" else "red" if categoria == "error" else "blue"
        mensajes += f'<div style="background: {color}; color: white; padding: 10px; margin: 10px 0; border-radius: 5px;"><strong>{mensaje}</strong></div>'
    
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>📝 {titulo}</title>
        <style>
            body {{ font-family: Arial; max-width: 600px; margin: 50px auto; padding: 20px; background: #f0f0f0; }}
            .container {{ background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            h1 {{ text-align: center; color: #333; }}
            .btn {{ padding: 10px 15px; margin: 5px; border: none; border-radius: 5px; cursor: pointer; text-decoration: none; display: inline-block; }}
            .btn-green {{ background: #28a745; color: white; }}
            .btn-blue {{ background: #007bff; color: white; }}
            .btn-red {{ background: #dc3545; color: white; }}
            .btn-yellow {{ background: #ffc107; color: black; }}
            .btn:hover {{ opacity: 0.8; }}
            input {{ width: 90%; padding: 10px; font-size: 16px; border: 1px solid #ddd; border-radius: 5px; }}
            .nombre-item {{ background: #f8f9fa; padding: 15px; margin: 10px 0; border-radius: 5px; border-left: 4px solid #007bff; }}
            .nombre-item h3 {{ margin: 0; color: #333; }}
            .acciones {{ margin-top: 10px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📝 Agenda Simple</h1>
            {mensajes}
            {contenido}
        </div>
    </body>
    </html>
    '''

# ===== LAS 4 RUTAS DEL CRUD =====

@app.route('/')
def index():
    """VER todos los nombres (READ)"""
    
    if not nombres:
        contenido = '''
            <div style="text-align: center; padding: 50px;">
                <h2>📭 No hay nombres</h2>
                <p>¡Agrega el primer nombre!</p>
                <a href="/create" class="btn btn-green">➕ Agregar Nombre</a>
            </div>
        '''
    else:
        lista_nombres = ""
        for i, nombre in enumerate(nombres):
            lista_nombres += f'''
                <div class="nombre-item">
                    <h3>👤 {nombre}</h3>
                    <div class="acciones">
                        <a href="/edit/{i}" class="btn btn-yellow">✏️ Editar</a>
                        <a href="/delete/{i}" class="btn btn-red" onclick="return confirm('¿Eliminar {nombre}?')">🗑️ Eliminar</a>
                    </div>
                </div>
            '''
        
        contenido = f'''
            <div style="text-align: center; margin-bottom: 20px;">
                <a href="/create" class="btn btn-green">➕ Agregar Nombre</a>
            </div>
            <h2>👥 Lista de Nombres ({len(nombres)})</h2>
            {lista_nombres}
        '''
    
    return pagina_html("Lista de Nombres", contenido)

@app.route('/create', methods=['GET', 'POST'])
def create():
    """AGREGAR nuevo nombre (CREATE)"""
    
    if request.method == 'POST':
        nuevo_nombre = request.form['nombre'].strip()
        
        if not nuevo_nombre:
            flash('¡El nombre no puede estar vacío!', 'error')
        elif nuevo_nombre in nombres:
            flash('¡Ese nombre ya existe!', 'error')  
        else:
            nombres.append(nuevo_nombre)
            flash(f'¡{nuevo_nombre} agregado!', 'success')
            return redirect('/')
    
    contenido = '''
        <h2>➕ Agregar Nombre</h2>
        <form method="POST">
            <p><strong>Nombre completo:</strong></p>
            <input type="text" name="nombre" placeholder="Ej: Juan Pérez" required>
            <br><br>
            <div style="text-align: center;">
                <a href="/" class="btn btn-red">❌ Cancelar</a>
                <button type="submit" class="btn btn-green">💾 Guardar</button>
            </div>
        </form>
    '''
    
    return pagina_html("Agregar Nombre", contenido)

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit(index):
    """EDITAR nombre (UPDATE)"""
    
    if index < 0 or index >= len(nombres):
        flash('¡Nombre no encontrado!', 'error')
        return redirect('/')
    
    if request.method == 'POST':
        nuevo_nombre = request.form['nombre'].strip()
        
        if not nuevo_nombre:
            flash('¡El nombre no puede estar vacío!', 'error')
        else:
            nombre_original = nombres[index]
            nombres[index] = nuevo_nombre
            flash(f'¡{nombre_original} → {nuevo_nombre}!', 'success')
            return redirect('/')
    
    contenido = f'''
        <h2>✏️ Editar Nombre</h2>
        <form method="POST">
            <p><strong>Nombre actual:</strong> {nombres[index]}</p>
            <p><strong>Nuevo nombre:</strong></p>
            <input type="text" name="nombre" value="{nombres[index]}" required>
            <br><br>
            <div style="text-align: center;">
                <a href="/" class="btn btn-red">❌ Cancelar</a>
                <button type="submit" class="btn btn-blue">💾 Actualizar</button>
            </div>
        </form>
    '''
    
    return pagina_html("Editar Nombre", contenido)

@app.route('/delete/<int:index>')
def delete(index):
    """ELIMINAR nombre (DELETE)"""
    
    if index < 0 or index >= len(nombres):
        flash('¡Nombre no encontrado!', 'error')
    else:
        nombre_eliminado = nombres.pop(index)
        flash(f'¡{nombre_eliminado} eliminado!', 'info')
    
    return redirect('/')

# ===== EJECUTAR LA APP =====
if __name__ == '__main__':
    print("🚀 Iniciando servidor...")
    print("📝 Ve a: http://127.0.0.1:5000")
    print("⏹️  Para parar: Ctrl+C")
    app.run(debug=True)

