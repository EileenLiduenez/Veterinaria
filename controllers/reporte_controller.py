# controllers/reporte_controller.py
from models.paciente_model import Paciente
from models.cita_model import Cita
from models.personal_model import PersonalMedico
from models.usuario_model import Usuario
from models.database import get_db_connection

class ReporteController:
    @staticmethod
    def generar_reporte_pacientes():
        """Genera reporte de pacientes"""
        try:
            pacientes = Paciente.obtener_todos()
            total = Paciente.contar()
            
            # Estadísticas por tipo de animal
            tipos_animal = {}
            for paciente in pacientes:
                tipo = paciente.tipo_animal.lower()
                tipos_animal[tipo] = tipos_animal.get(tipo, 0) + 1
            
            return True, {
                'total_pacientes': total,
                'por_tipo_animal': tipos_animal,
                'pacientes': pacientes
            }
            
        except Exception as e:
            return False, f"Error al generar reporte de pacientes: {e}"
    
    @staticmethod
    def generar_reporte_citas():
        """Genera reporte de citas"""
        try:
            citas = Cita.obtener_todas()
            total = Cita.contar_por_estado()
            programadas = Cita.contar_por_estado("programada")
            completadas = Cita.contar_por_estado("completada")
            canceladas = Cita.contar_por_estado("cancelada")
            
            # Citas por mes (ejemplo simplificado)
            from datetime import datetime
            citas_por_mes = {}
            for cita in citas:
                if hasattr(cita, 'fecha_hora'):
                    try:
                        fecha = datetime.strptime(cita.fecha_hora, '%Y-%m-%d %H:%M')
                        mes = fecha.strftime('%Y-%m')
                        citas_por_mes[mes] = citas_por_mes.get(mes, 0) + 1
                    except:
                        pass
            
            return True, {
                'total_citas': total,
                'programadas': programadas,
                'completadas': completadas,
                'canceladas': canceladas,
                'citas_por_mes': citas_por_mes,
                'citas': citas
            }
            
        except Exception as e:
            return False, f"Error al generar reporte de citas: {e}"
    
    @staticmethod
    def generar_reporte_personal():
        """Genera reporte de personal médico"""
        try:
            personal = PersonalMedico.obtener_todos(activos_only=False)
            total = PersonalMedico.contar(activos_only=False)
            activos = PersonalMedico.contar(activos_only=True)
            inactivos = total - activos
            
            # Personal por especialidad
            por_especialidad = {}
            for pers in personal:
                especialidad = pers.especialidad
                por_especialidad[especialidad] = por_especialidad.get(especialidad, 0) + 1
            
            return True, {
                'total_personal': total,
                'activos': activos,
                'inactivos': inactivos,
                'por_especialidad': por_especialidad,
                'personal': personal
            }
            
        except Exception as e:
            return False, f"Error al generar reporte de personal: {e}"
    
    @staticmethod
    def generar_reporte_estadisticas():
        """Genera reporte general de estadísticas"""
        try:
            # Obtener todos los datos
            total_pacientes = Paciente.contar()
            total_citas = Cita.contar_por_estado()
            total_personal = PersonalMedico.contar(activos_only=True)
            total_usuarios = Usuario.contar()
            
            # Citas del mes actual (ejemplo simplificado)
            from datetime import datetime
            mes_actual = datetime.now().strftime('%Y-%m')
            citas_mes_actual = 0
            
            citas = Cita.obtener_todas()
            for cita in citas:
                if hasattr(cita, 'fecha_hora'):
                    try:
                        fecha = datetime.strptime(cita.fecha_hora, '%Y-%m-%d %H:%M')
                        if fecha.strftime('%Y-%m') == mes_actual:
                            citas_mes_actual += 1
                    except:
                        pass
            
            return True, {
                'total_pacientes': total_pacientes,
                'total_citas': total_citas,
                'total_personal': total_personal,
                'total_usuarios': total_usuarios,
                'citas_mes_actual': citas_mes_actual,
                'fecha_generacion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            return False, f"Error al generar reporte de estadísticas: {e}"
    
    @staticmethod
    def generar_reporte_completo():
        """Genera un reporte completo con todos los datos"""
        try:
            # Obtener todos los datos
            exito_pacientes, datos_pacientes = ReporteController.generar_reporte_pacientes()
            exito_citas, datos_citas = ReporteController.generar_reporte_citas()
            exito_personal, datos_personal = ReporteController.generar_reporte_personal()
            exito_estadisticas, datos_estadisticas = ReporteController.generar_reporte_estadisticas()
            
            if all([exito_pacientes, exito_citas, exito_personal, exito_estadisticas]):
                return True, {
                    'pacientes': datos_pacientes,
                    'citas': datos_citas,
                    'personal': datos_personal,
                    'estadisticas': datos_estadisticas
                }
            else:
                return False, "Error al generar algunos reportes"
                
        except Exception as e:
            return False, f"Error al generar reporte completo: {e}"