# controllers/cita_controller.py
from models.cita_model import Cita
from models.paciente_model import Paciente
from models.personal_model import PersonalMedico

class CitaController:
    @staticmethod
    def programar_cita(datos_cita, usuario_id):
        """Programa una nueva cita"""
        if not datos_cita:
            return False, "Datos de cita no válidos"
        
        try:
            # Verificar disponibilidad
            disponible = Cita.verificar_disponibilidad(
                datos_cita['personal_id'], 
                datos_cita['fecha_hora']
            )
            
            if not disponible:
                return False, "El personal médico no está disponible en ese horario"
            
            cita = Cita(
                paciente_id=datos_cita['paciente_id'],
                personal_id=datos_cita['personal_id'],
                usuario_id=usuario_id,
                fecha_hora=datos_cita['fecha_hora'],
                motivo=datos_cita['motivo']
            )
            
            if cita.guardar():
                return True, f"Cita programada exitosamente (ID: {cita.id})"
            else:
                return False, "Error al programar cita"
                
        except Exception as e:
            return False, f"Error al programar cita: {e}"
    
    @staticmethod
    def listar_citas():
        """Obtiene todas las citas"""
        try:
            citas = Cita.obtener_todas()
            return True, citas
        except Exception as e:
            return False, f"Error al obtener citas: {e}"
    
    @staticmethod
    def buscar_por_fecha(fecha):
        """Busca citas por fecha"""
        try:
            citas = Cita.buscar_por_fecha(fecha)
            return True, citas
        except Exception as e:
            return False, f"Error al buscar citas por fecha: {e}"
    
    @staticmethod
    def buscar_por_paciente(paciente_id):
        """Busca citas por paciente"""
        try:
            citas = Cita.buscar_por_paciente(paciente_id)
            return True, citas
        except Exception as e:
            return False, f"Error al buscar citas por paciente: {e}"
    
    @staticmethod
    def buscar_por_id(cita_id):
        """Busca cita por ID"""
        try:
            cita = Cita.buscar_por_id(cita_id)
            if cita:
                return True, cita
            else:
                return False, f"No se encontró cita con ID {cita_id}"
        except Exception as e:
            return False, f"Error al buscar cita: {e}"
    
    @staticmethod
    def completar_cita(cita_id, diagnostico):
        """Completa una cita con diagnóstico"""
        try:
            cita = Cita.buscar_por_id(cita_id)
            if not cita:
                return False, f"No se encontró cita con ID {cita_id}"
            
            if cita.estado == "completada":
                return False, "La cita ya está completada"
            
            if cita.estado == "cancelada":
                return False, "No se puede completar una cita cancelada"
            
            if cita.completar(diagnostico):
                return True, f"Cita #{cita_id} completada exitosamente"
            else:
                return False, "Error al completar cita"
                
        except Exception as e:
            return False, f"Error al completar cita: {e}"
    
    @staticmethod
    def cancelar_cita(cita_id):
        """Cancela una cita"""
        try:
            cita = Cita.buscar_por_id(cita_id)
            if not cita:
                return False, f"No se encontró cita con ID {cita_id}"
            
            if cita.estado == "cancelada":
                return False, "La cita ya está cancelada"
            
            if cita.cancelar():
                return True, f"Cita #{cita_id} cancelada exitosamente"
            else:
                return False, "Error al cancelar cita"
                
        except Exception as e:
            return False, f"Error al cancelar cita: {e}"
    
    @staticmethod
    def obtener_estadisticas():
        """Obtiene estadísticas de citas"""
        try:
            total = Cita.contar_por_estado()
            programadas = Cita.contar_por_estado("programada")
            completadas = Cita.contar_por_estado("completada")
            canceladas = Cita.contar_por_estado("cancelada")
            
            return True, {
                'total': total,
                'programadas': programadas,
                'completadas': completadas,
                'canceladas': canceladas
            }
        except Exception as e:
            return False, f"Error al obtener estadísticas: {e}"