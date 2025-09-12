# controllers/paciente_controller.py
from models.paciente_model import Paciente

class PacienteController:
    @staticmethod
    def registrar_paciente(datos_paciente):
        """Registra un nuevo paciente"""
        if not datos_paciente:
            return False, "Datos del paciente no válidos"
        
        try:
            paciente = Paciente(**datos_paciente)
            exito = paciente.guardar()
            
            if exito:
                return True, f"Paciente '{paciente.nombre_mascota}' registrado exitosamente (ID: {paciente.id})"
            else:
                return False, "Error al guardar el paciente"
                
        except Exception as e:
            return False, f"Error al registrar paciente: {e}"
    
    @staticmethod
    def listar_pacientes():
        """Obtiene todos los pacientes"""
        try:
            pacientes = Paciente.obtener_todos()
            return True, pacientes
        except Exception as e:
            return False, f"Error al obtener pacientes: {e}"
    
    @staticmethod
    def buscar_paciente_por_id(paciente_id):
        """Busca un paciente por su ID"""
        try:
            pacientes = Paciente.obtener_todos()
            for paciente in pacientes:
                if paciente.id == paciente_id:
                    return True, paciente
            
            return False, f"No se encontró paciente con ID {paciente_id}"
            
        except Exception as e:
            return False, f"Error al buscar paciente: {e}"
    
    @staticmethod
    def contar_pacientes():
        """Cuenta el total de pacientes"""
        try:
            total = Paciente.contar()
            return True, total
        except Exception as e:
            return False, f"Error al contar pacientes: {e}"
        

    # controllers/paciente_controller.py (agregar estos métodos)
    @staticmethod
    def actualizar_paciente(paciente_id, datos_actualizados):
        """Actualiza un paciente existente"""
        try:
            success, message = Paciente.actualizar_paciente(paciente_id, datos_actualizados)
            return success, message
        except Exception as e:
            return False, f"Error al actualizar paciente: {e}"

    @staticmethod
    def eliminar_paciente(paciente_id):
        """Elimina un paciente"""
        try:
            success, message = Paciente.eliminar_paciente(paciente_id)
            return success, message
        except Exception as e:
            return False, f"Error al eliminar paciente: {e}"