# controllers/usuario_controller.py
from models.usuario_model import Usuario

class UsuarioController:
    def __init__(self):
        self.usuario_actual = None
    
    def iniciar_sesion(self, username, password):
        """Intenta iniciar sesión con las credenciales"""
        usuario = Usuario.autenticar(username, password)
        
        if usuario:
            self.usuario_actual = usuario
            return True, "Inicio de sesión exitoso"
        else:
            return False, "Credenciales incorrectas"
    
    def cerrar_sesion(self):
        """Cierra la sesión actual"""
        self.usuario_actual = None
        return True, "Sesión cerrada"
    
    def crear_usuario(self, datos_usuario):
        """Crea un nuevo usuario"""
        if not datos_usuario:
            return False, "Datos de usuario no válidos"
        
        # Verificar permisos (solo admin puede crear usuarios)
        if not self.usuario_actual or not self.usuario_actual.tiene_permiso('admin'):
            return False, "Permisos insuficientes para crear usuarios"
        
        try:
            usuario = Usuario(
                username=datos_usuario['username'],
                password=datos_usuario['password'],
                nivel=datos_usuario['nivel']
            )
            
            if usuario.guardar():
                return True, f"Usuario '{usuario.username}' creado exitosamente"
            else:
                return False, "Error al crear usuario"
                
        except Exception as e:
            return False, f"Error: {e}"
    
    def listar_usuarios(self):
        """Obtiene la lista de usuarios"""
        if not self.usuario_actual or not self.usuario_actual.tiene_permiso('admin'):
            return False, "Permisos insuficientes para ver usuarios"
        
        try:
            usuarios = Usuario.obtener_todos()
            return True, usuarios
        except Exception as e:
            return False, f"Error al obtener usuarios: {e}"
    
    def usuario_autenticado(self):
        """Verifica si hay un usuario autenticado"""
        return self.usuario_actual is not None
    
    def obtener_permisos(self):
        """Obtiene el nivel de permisos del usuario actual"""
        if self.usuario_actual:
            return self.usuario_actual.nivel
        return None
    
        # controllers/usuario_controller.py (actualizar el método tiene_permiso)
    def tiene_permiso(self, permiso_requerido):
        """Verifica si el usuario tiene el permiso requerido"""
        # Los permisos jerárquicos
        if self.nivel == 'admin':
            return True  # Admin tiene acceso a todo
        elif self.nivel == 'veterinario':
            return permiso_requerido in ['veterinario', 'recepcion']
        elif self.nivel == 'recepcion':
            return permiso_requerido == 'recepcion'
        return False
    
    # controllers/usuario_controller.py (agregar estos métodos)
    @staticmethod
    def eliminar_usuario(usuario_id, usuario_actual):
        """Elimina un usuario (solo admin puede eliminar)"""
        # Verificar permisos
        if not usuario_actual or not usuario_actual.tiene_permiso('admin'):
            return False, "Permisos insuficientes para eliminar usuarios"
        
        try:
            success, message = Usuario.eliminar_usuario(usuario_id)
            return success, message
        except Exception as e:
            return False, f"Error al eliminar usuario: {e}"

    @staticmethod
    def buscar_usuario_por_id(usuario_id):
        """Busca un usuario por ID"""
        try:
            usuario = Usuario.buscar_por_id(usuario_id)
            if usuario:
                return True, usuario
            else:
                return False, f"No se encontró usuario con ID {usuario_id}"
        except Exception as e:
            return False, f"Error al buscar usuario: {e}"