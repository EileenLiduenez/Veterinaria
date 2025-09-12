# controllers/personal_controller.py
from models.personal_model import PersonalMedico

class PersonalController:
    @staticmethod
    def registrar_personal(datos_personal):
        """Registra nuevo personal médico"""
        if not datos_personal:
            return False, "Datos del personal no válidos"
        
        try:
            personal = PersonalMedico(
                nombre=datos_personal['nombre'],
                especialidad=datos_personal['especialidad'],
                telefono=datos_personal['telefono']
            )
            
            if personal.guardar():
                return True, f"Personal '{personal.nombre}' registrado exitosamente (ID: {personal.id})"
            else:
                return False, "Error al guardar el personal"
                
        except Exception as e:
            return False, f"Error al registrar personal: {e}"
    
    @staticmethod
    def listar_personal(activos_only=True):
        """Obtiene lista de personal médico"""
        try:
            personal = PersonalMedico.obtener_todos(activos_only)
            return True, personal
        except Exception as e:
            return False, f"Error al obtener personal: {e}"
    
    @staticmethod
    def buscar_por_id(personal_id):
        """Busca personal por ID"""
        try:
            personal = PersonalMedico.buscar_por_id(personal_id)
            if personal:
                return True, personal
            else:
                return False, f"No se encontró personal con ID {personal_id}"
        except Exception as e:
            return False, f"Error al buscar personal: {e}"
    
    @staticmethod
    def buscar_por_especialidad(especialidad):
        """Busca personal por especialidad"""
        try:
            personal = PersonalMedico.buscar_por_especialidad(especialidad)
            return True, personal
        except Exception as e:
            return False, f"Error al buscar por especialidad: {e}"
    
    @staticmethod
    def cambiar_estado(personal_id, activar=True):
        """Cambia el estado activo/inactivo del personal"""
        try:
            personal = PersonalMedico.buscar_por_id(personal_id)
            if not personal:
                return False, f"No se encontró personal con ID {personal_id}"
            
            if activar:
                personal.activar()
                accion = "activado"
            else:
                personal.desactivar()
                accion = "desactivado"
            
            return True, f"Personal '{personal.nombre}' {accion} exitosamente"
            
        except Exception as e:
            return False, f"Error al cambiar estado: {e}"
    
    @staticmethod
    def contar_personal(activos_only=True):
        """Cuenta el personal médico"""
        try:
            total = PersonalMedico.contar(activos_only)
            return True, total
        except Exception as e:
            return False, f"Error al contar personal: {e}"
        
    # controllers/personal_controller.py (agregar este método)
    @staticmethod
    def eliminar_personal(personal_id):
        """Elimina personal médico"""
        try:
            success, message = PersonalMedico.eliminar_personal(personal_id)
            return success, message
        except Exception as e:
            return False, f"Error al eliminar personal: {e}"