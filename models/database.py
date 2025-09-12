# models/database.py
import sqlite3
import os
import hashlib

DB_NAME = 'veterinaria.db'

def get_db_connection():
    """Crea y devuelve una conexión a la base de datos"""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
    return conn

def init_db():
    """Inicializa la base de datos con las tablas necesarias"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Crear tabla de usuarios si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            nivel TEXT NOT NULL DEFAULT 'recepcion'
        )
    ''')
    
    # Crear tabla de pacientes si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_animal TEXT NOT NULL,
            raza TEXT NOT NULL,
            nombre_mascota TEXT NOT NULL,
            sexo TEXT NOT NULL,
            peso REAL NOT NULL,
            alimentacion TEXT NOT NULL,
            fecha_nacimiento TEXT NOT NULL,
            nombre_propietario TEXT NOT NULL
        )
    ''')
    
    # Crear tabla de personal médico si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS personal_medico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            especialidad TEXT NOT NULL,
            telefono TEXT NOT NULL,
            activo INTEGER DEFAULT 1
        )
    ''')
    
    # Crear tabla de citas si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            paciente_id INTEGER NOT NULL,
            personal_id INTEGER NOT NULL,
            usuario_id INTEGER NOT NULL,
            fecha_hora TEXT NOT NULL,
            motivo TEXT NOT NULL,
            diagnostico TEXT,
            estado TEXT DEFAULT 'programada',
            FOREIGN KEY (paciente_id) REFERENCES pacientes (id),
            FOREIGN KEY (personal_id) REFERENCES personal_medico (id),
            FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        )
    ''')
    
    # Crear usuario admin por defecto si no existe
    cursor.execute('SELECT COUNT(*) as total FROM usuarios')
    if cursor.fetchone()['total'] == 0:
        hashed_password = hashlib.sha256('admin123'.encode()).hexdigest()
        cursor.execute(
            'INSERT INTO usuarios (username, password, nivel) VALUES (?, ?, ?)',
            ('admin', hashed_password, 'admin')
        )
        print("✅ Usuario admin creado (username: admin, password: admin123)")
    
    # Crear algún personal médico de ejemplo si no existe
    cursor.execute('SELECT COUNT(*) as total FROM personal_medico')
    if cursor.fetchone()['total'] == 0:
        cursor.execute(
            'INSERT INTO personal_medico (nombre, especialidad, telefono) VALUES (?, ?, ?)',
            ('Dr. Carlos Rodríguez', 'Medicina General', '555-1234')
        )
        cursor.execute(
            'INSERT INTO personal_medico (nombre, especialidad, telefono) VALUES (?, ?, ?)',
            ('Dra. Ana García', 'Cirugía', '555-5678')
        )
        print("✅ Personal médico de ejemplo creado")
    
    conn.commit()
    conn.close()
    print("✅ Base de datos inicializada correctamente")

def backup_db():
    """Crea una copia de seguridad de la base de datos"""
    import shutil
    import datetime
    
    if os.path.exists(DB_NAME):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"backup_{timestamp}_{DB_NAME}"
        shutil.copy2(DB_NAME, backup_name)
        print(f"✅ Copia de seguridad creada: {backup_name}")
        return True
    return False

def restore_db(backup_file):
    """Restaura la base de datos desde una copia de seguridad"""
    import shutil
    
    if os.path.exists(backup_file):
        shutil.copy2(backup_file, DB_NAME)
        print(f"✅ Base de datos restaurada desde: {backup_file}")
        return True
    return False

def check_db_integrity():
    """Verifica la integridad de la base de datos"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute("PRAGMA integrity_check")
        result = cursor.fetchone()
        print(f"🔍 Integridad de la base de datos: {result[0]}")
        return result[0] == "ok"
    except Exception as e:
        print(f"❌ Error al verificar integridad: {e}")
        return False
    finally:
        conn.close()

def get_db_stats():
    """Obtiene estadísticas de la base de datos"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    stats = {}
    
    try:
        # Contar registros en cada tabla
        tablas = ['usuarios', 'pacientes', 'personal_medico', 'citas']
        
        for tabla in tablas:
            cursor.execute(f'SELECT COUNT(*) as total FROM {tabla}')
            stats[tabla] = cursor.fetchone()['total']
        
        # Tamaño de la base de datos
        stats['tamaño'] = os.path.getsize(DB_NAME) if os.path.exists(DB_NAME) else 0
        
        return stats
        
    except Exception as e:
        print(f"❌ Error al obtener estadísticas: {e}")
        return {}
    finally:
        conn.close()

# Ejecutar inicialización automáticamente al importar el módulo
if __name__ != "__main__":
    init_db()