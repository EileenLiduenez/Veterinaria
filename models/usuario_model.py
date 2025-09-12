# models/usuario_model.py
from models.database import get_db_connection
import hashlib

class Usuario:
    def __init__(self, username, password, nivel="usuario", id=None):
        self.id = id
        self.username = username
        self.password = self._hash_password(password)
        self.nivel = nivel  # admin, veterinario, recepcion
    
    def _hash_password(self, password):
        """Encripta la contraseña usando SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def __str__(self):
        return f"Usuario {self.id}: {self.username} ({self.nivel})"
    
    def guardar(self):
        """Guarda el usuario en la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO usuarios (username, password, nivel)
                VALUES (?, ?, ?)
            ''', (self.username, self.password, self.nivel))
            
            conn.commit()
            self.id = cursor.lastrowid
            print(f"✅ Usuario '{self.username}' creado exitosamente")
            return True
            
        except sqlite3.IntegrityError:
            print(f"❌ Error: El usuario '{self.username}' ya existe")
            return False
        except Exception as e:
            print(f"❌ Error al guardar usuario: {e}")
            return False
        finally:
            conn.close()
    
    @staticmethod
    def autenticar(username, password):
        """Autentica un usuario"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            cursor.execute('''
                SELECT * FROM usuarios 
                WHERE username = ? AND password = ?
            ''', (username, hashed_password))
            
            usuario_data = cursor.fetchone()
            
            if usuario_data:
                return Usuario(
                    id=usuario_data['id'],
                    username=usuario_data['username'],
                    password=usuario_data['password'],
                    nivel=usuario_data['nivel']
                )
            return None
            
        except Exception as e:
            print(f"❌ Error en autenticación: {e}")
            return None
        finally:
            conn.close()
    
    @staticmethod
    def obtener_todos():
        """Obtiene todos los usuarios"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM usuarios ORDER BY id')
            usuarios_data = cursor.fetchall()
            
            usuarios = []
            for data in usuarios_data:
                usuario = Usuario(
                    id=data['id'],
                    username=data['username'],
                    password=data['password'],
                    nivel=data['nivel']
                )
                usuarios.append(usuario)
            
            return usuarios
            
        except Exception as e:
            print(f"❌ Error al obtener usuarios: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def contar():
        """Cuenta cuántos usuarios hay"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) as total FROM usuarios')
            resultado = cursor.fetchone()
            return resultado['total']
        except Exception as e:
            print(f"❌ Error al contar usuarios: {e}")
            return 0
        finally:
            conn.close()

        # models/usuario_model.py (actualizar el método tiene_permiso)
    def tiene_permiso(self, permiso_requerido):
        """Verifica si el usuario tiene el permiso requerido"""
        # Admin tiene acceso a TODO
        if self.nivel == 'admin':
            return True
        
        # Jerarquía de permisos
        permisos = {
            'veterinario': ['veterinario', 'recepcion'],
            'recepcion': ['recepcion']
        }
        
        return permiso_requerido in permisos.get(self.nivel, [])
    
        # models/usuario_model.py (agregar estos métodos)
    @staticmethod
    def eliminar_usuario(usuario_id):
        """Elimina un usuario (solo admin puede eliminar)"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # No permitir eliminar al usuario admin principal
            cursor.execute('SELECT username FROM usuarios WHERE id = ?', (usuario_id,))
            usuario = cursor.fetchone()
            
            if usuario and usuario['username'] == 'admin':
                return False, "No se puede eliminar al usuario administrador principal"
            
            cursor.execute('DELETE FROM usuarios WHERE id = ?', (usuario_id,))
            conn.commit()
            
            if cursor.rowcount > 0:
                return True, "Usuario eliminado exitosamente"
            else:
                return False, "No se encontró el usuario"
                
        except Exception as e:
            return False, f"Error al eliminar usuario: {e}"
        finally:
            conn.close()

    @staticmethod
    def buscar_por_id(usuario_id):
        """Busca un usuario por su ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM usuarios WHERE id = ?', (usuario_id,))
            data = cursor.fetchone()
            
            if data:
                return Usuario(
                    id=data['id'],
                    username=data['username'],
                    password=data['password'],
                    nivel=data['nivel']
                )
            return None
                
        except Exception as e:
            print(f"❌ Error al buscar usuario: {e}")
            return None
        finally:
            conn.close()