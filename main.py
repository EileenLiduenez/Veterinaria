# main.py
from models.database import init_db
from views.paciente_view import PacienteView
from controllers.paciente_controller import PacienteController
from views.usuario_view import UsuarioView
from controllers.usuario_controller import UsuarioController
from views.personal_view import PersonalView
from controllers.personal_controller import PersonalController
from views.cita_view import CitaView
from controllers.cita_controller import CitaController
from models.paciente_model import Paciente
from models.personal_model import PersonalMedico
from views.reporte_view import ReporteView
from controllers.reporte_controller import ReporteController
from datetime import datetime

def modulo_usuarios(usuario_controller):
    """Módulo de gestión de usuarios"""
    while True:
        UsuarioView.mostrar_menu_usuarios()
        
        try:
            opcion = int(input("\nSelecciona una opción (1-5): ").strip())
            
            if opcion == 1:
                # Iniciar sesión
                if usuario_controller.usuario_autenticado():
                    UsuarioView.mostrar_mensaje("Ya hay una sesión activa", "info")
                    continue
                
                username, password = UsuarioView.obtener_credenciales()
                exito, mensaje = usuario_controller.iniciar_sesion(username, password)
                
                if exito:
                    UsuarioView.mostrar_mensaje(mensaje, "success")
                    UsuarioView.bienvenida_usuario(usuario_controller.usuario_actual)
                else:
                    UsuarioView.mostrar_mensaje(mensaje, "error")
            
            elif opcion == 2:
                # Crear usuario
                datos = UsuarioView.obtener_datos_usuario()
                if datos:
                    exito, mensaje = usuario_controller.crear_usuario(datos)
                    UsuarioView.mostrar_mensaje(mensaje, "success" if exito else "error")
            
            elif opcion == 3:
                # Listar usuarios - MEJORADO
                if not usuario_controller.usuario_autenticado():
                    UsuarioView.mostrar_mensaje("Debes iniciar sesión primero", "error")
                    continue
                
                if not usuario_controller.usuario_actual.tiene_permiso('admin'):
                    UsuarioView.mostrar_mensaje("Solo los administradores pueden ver la lista de usuarios", "error")
                    continue
                
                exito, resultado = usuario_controller.listar_usuarios()
                if exito:
                    UsuarioView.mostrar_lista_usuarios(resultado)
                else:
                    UsuarioView.mostrar_mensaje(resultado, "error")
            
            elif opcion == 4:
                # Eliminar usuario - NUEVO
                if not usuario_controller.usuario_autenticado():
                    UsuarioView.mostrar_mensaje("Debes iniciar sesión primero", "error")
                    continue
                
                if not usuario_controller.usuario_actual.tiene_permiso('admin'):
                    UsuarioView.mostrar_mensaje("Solo los administradores pueden eliminar usuarios", "error")
                    continue
                
                usuario_id = UsuarioView.solicitar_id_usuario()
                if usuario_id is not None:
                    exito, resultado = UsuarioController.buscar_usuario_por_id(usuario_id)
                    if exito:
                        UsuarioView.mostrar_mensaje(f"Usuario encontrado: {resultado.username} ({resultado.nivel})", "info")
                        if UsuarioView.confirmar_eliminacion_usuario(resultado):
                            exito, mensaje = UsuarioController.eliminar_usuario(usuario_id, usuario_controller.usuario_actual)
                            UsuarioView.mostrar_mensaje(mensaje, "success" if exito else "error")
                    else:
                        UsuarioView.mostrar_mensaje(resultado, "error")
            
            elif opcion == 5:
                # Volver al menú principal
                break
            
            else:
                UsuarioView.mostrar_mensaje("Opción no válida", "error")
                
        except ValueError:
            UsuarioView.mostrar_mensaje("Debes ingresar un número válido", "error")
        except Exception as e:
            UsuarioView.mostrar_mensaje(f"Error inesperado: {e}", "error")

def modulo_pacientes(usuario_controller):
    """Módulo de gestión de pacientes"""
    if not usuario_controller.usuario_autenticado():
        PacienteView.mostrar_mensaje("Debes iniciar sesión primero", "error")
        return
    
    # Verificar permisos mínimos (recepcion puede gestionar pacientes)
    if usuario_controller.obtener_permisos() not in ['admin', 'veterinario', 'recepcion']:
        PacienteView.mostrar_mensaje("Permisos insuficientes", "error")
        return
    
    while True:
        PacienteView.mostrar_menu()
        opcion = PacienteView.obtener_opcion()
        
        if opcion == 1:
            # Registrar nuevo paciente
            datos = PacienteView.obtener_datos_paciente()
            if datos:
                exito, mensaje = PacienteController.registrar_paciente(datos)
                PacienteView.mostrar_mensaje(mensaje, "success" if exito else "error")
        
        elif opcion == 2:
            # Listar todos los pacientes
            exito, resultado = PacienteController.listar_pacientes()
            if exito:
                PacienteView.mostrar_lista_pacientes(resultado)
            else:
                PacienteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 3:
            # Buscar paciente por ID
            paciente_id = PacienteView.solicitar_id_paciente()
            if paciente_id is not None:
                exito, resultado = PacienteController.buscar_paciente_por_id(paciente_id)
                if exito:
                    PacienteView.mostrar_paciente(resultado)
                else:
                    PacienteView.mostrar_mensaje(resultado, "error")

        elif opcion == 4:
            # Actualizar paciente - NUEVO
            paciente_id = PacienteView.solicitar_id_paciente()
            if paciente_id is not None:
                exito, resultado = PacienteController.buscar_paciente_por_id(paciente_id)
                if exito:
                    PacienteView.mostrar_paciente(resultado)
                    datos = PacienteView.obtener_datos_actualizacion(resultado)
                    if datos:
                        exito, mensaje = PacienteController.actualizar_paciente(paciente_id, datos)
                        PacienteView.mostrar_mensaje(mensaje, "success" if exito else "error")
                else:
                    PacienteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 5:
            # Eliminar paciente - NUEVO
            paciente_id = PacienteView.solicitar_id_paciente()
            if paciente_id is not None:
                exito, resultado = PacienteController.buscar_paciente_por_id(paciente_id)
                if exito:
                    PacienteView.mostrar_paciente(resultado)
                    if PacienteView.confirmar_eliminacion(resultado):
                        exito, mensaje = PacienteController.eliminar_paciente(paciente_id)
                        PacienteView.mostrar_mensaje(mensaje, "success" if exito else "error")
                else:
                    PacienteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 6:  # ← ¡ESTA ES LA OPCIÓN CORRECTA!
            # Volver al menú principal
            print("Volviendo al menú principal...")
            break
        
        else:
            PacienteView.mostrar_mensaje("Opción no válida. Por favor elige 1-6", "error")  # ← Actualizado a 1-6

def modulo_personal(usuario_controller):
    """Módulo de gestión de personal médico"""
    if not usuario_controller.usuario_autenticado():
        PersonalView.mostrar_mensaje("Debes iniciar sesión primero", "error")
        return
    
    # VERIFICACIÓN CORREGIDA - Solo admin puede gestionar personal
    if usuario_controller.obtener_permisos() != 'admin':
        PersonalView.mostrar_mensaje("❌ Permisos insuficientes. Solo administradores pueden gestionar personal médico.", "error")
        return
    
    while True:
        PersonalView.mostrar_menu()
        opcion = PersonalView.obtener_opcion()
        
        if opcion == 1:
            # Registrar nuevo personal
            datos = PersonalView.obtener_datos_personal()
            if datos:
                exito, mensaje = PersonalController.registrar_personal(datos)
                PersonalView.mostrar_mensaje(mensaje, "success" if exito else "error")
        
        elif opcion == 2:
            # Listar personal activo
            exito, resultado = PersonalController.listar_personal(activos_only=True)
            if exito:
                PersonalView.mostrar_lista_personal(resultado, "Personal Activo")
            else:
                PersonalView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 3:
            # Listar todo el personal
            exito, resultado = PersonalController.listar_personal(activos_only=False)
            if exito:
                PersonalView.mostrar_lista_personal(resultado, "Todo el Personal")
            else:
                PersonalView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 4:
            # Buscar por especialidad
            especialidad = PersonalView.solicitar_especialidad()
            if especialidad:
                exito, resultado = PersonalController.buscar_por_especialidad(especialidad)
                if exito:
                    titulo = f"Personal con especialidad: {especialidad}"
                    PersonalView.mostrar_lista_personal(resultado, titulo)
                else:
                    PersonalView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 5:
            # Cambiar estado activo/inactivo
            personal_id = PersonalView.solicitar_id_personal()
            if personal_id is not None:
                # Primero buscar para mostrar info
                exito, resultado = PersonalController.buscar_por_id(personal_id)
                if exito:
                    PersonalView.mostrar_personal(resultado)
                    if resultado.activo:
                        # Desactivar
                        if PersonalView.confirmar_accion("¿Desactivar este personal?"):
                            exito, mensaje = PersonalController.cambiar_estado(personal_id, False)
                            PersonalView.mostrar_mensaje(mensaje, "success" if exito else "error")
                    else:
                        # Activar
                        if PersonalView.confirmar_accion("¿Activar este personal?"):
                            exito, mensaje = PersonalController.cambiar_estado(personal_id, True)
                            PersonalView.mostrar_mensaje(mensaje, "success" if exito else "error")
                else:
                    PersonalView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 6:
            # Eliminar personal - NUEVO
            personal_id = PersonalView.solicitar_id_personal()
            if personal_id is not None:
                # Primero buscar para mostrar info
                exito, resultado = PersonalController.buscar_por_id(personal_id)
                if exito:
                    PersonalView.mostrar_personal(resultado)
                    if PersonalView.confirmar_accion("¿Estás seguro de eliminar este personal médico?"):
                        exito, mensaje = PersonalController.eliminar_personal(personal_id)
                        PersonalView.mostrar_mensaje(mensaje, "success" if exito else "error")
                else:
                    PersonalView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 7: 
            # Volver al menú principal
            break
        
        else:
            PersonalView.mostrar_mensaje("Opción no válida. Por favor elige 1-7", "error") 

def modulo_citas(usuario_controller):
    """Módulo de gestión de citas"""
    if not usuario_controller.usuario_autenticado():
        CitaView.mostrar_mensaje("Debes iniciar sesión primero", "error")
        return
    
    # Solo recepcion, veterinario y admin pueden gestionar citas
    if usuario_controller.obtener_permisos() not in ['admin', 'veterinario', 'recepcion']:
        CitaView.mostrar_mensaje("Permisos insuficientes", "error")
        return
    
    while True:
        CitaView.mostrar_menu()
        opcion = CitaView.obtener_opcion()
        
        if opcion == 1:
            # Programar nueva cita
            pacientes = Paciente.obtener_todos()
            personal = PersonalMedico.obtener_todos(activos_only=True)
            
            if not pacientes:
                CitaView.mostrar_mensaje("No hay pacientes registrados", "error")
                continue
            
            if not personal:
                CitaView.mostrar_mensaje("No hay personal médico disponible", "error")
                continue
            
            datos = CitaView.obtener_datos_cita(pacientes, personal)
            if datos:
                exito, mensaje = CitaController.programar_cita(datos, usuario_controller.usuario_actual.id)
                CitaView.mostrar_mensaje(mensaje, "success" if exito else "error")
        
        elif opcion == 2:
            # Listar todas las citas
            exito, resultado = CitaController.listar_citas()
            if exito:
                CitaView.mostrar_lista_citas(resultado, "TODAS LAS CITAS")
            else:
                CitaView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 3:
            # Buscar por fecha
            fecha = CitaView.solicitar_fecha()
            if fecha:
                exito, resultado = CitaController.buscar_por_fecha(fecha)
                if exito:
                    titulo = f"CITAS DEL {fecha}"
                    CitaView.mostrar_lista_citas(resultado, titulo)
                else:
                    CitaView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 4:
            # Buscar por paciente
            paciente_id = CitaView.solicitar_id_cita()
            if paciente_id is not None:
                exito, resultado = CitaController.buscar_por_paciente(paciente_id)
                if exito:
                    titulo = f"CITAS DEL PACIENTE ID: {paciente_id}"
                    CitaView.mostrar_lista_citas(resultado, titulo)
                else:
                    CitaView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 5:
            # Completar cita
            cita_id = CitaView.solicitar_id_cita()
            if cita_id is not None:
                diagnostico = CitaView.solicitar_diagnostico()
                if diagnostico:
                    exito, mensaje = CitaController.completar_cita(cita_id, diagnostico)
                    CitaView.mostrar_mensaje(mensaje, "success" if exito else "error")
        
        elif opcion == 6:
            # Cancelar cita
            cita_id = CitaView.solicitar_id_cita()
            if cita_id is not None:
                if CitaView.confirmar_accion("¿Estás seguro de cancelar esta cita?"):
                    exito, mensaje = CitaController.cancelar_cita(cita_id)
                    CitaView.mostrar_mensaje(mensaje, "success" if exito else "error")
        
        elif opcion == 7:
            # Volver al menú principal
            break
        
        else:
            CitaView.mostrar_mensaje("Opción no válida", "error")

def modulo_reportes(usuario_controller):
    """Módulo de generación de reportes"""
    if not usuario_controller.usuario_autenticado():
        ReporteView.mostrar_mensaje("Debes iniciar sesión primero", "error")
        return
    
    # Solo admin y veterinario pueden generar reportes
    if usuario_controller.obtener_permisos() not in ['admin', 'veterinario']:
        ReporteView.mostrar_mensaje("Permisos insuficientes. Se requiere nivel admin o veterinario.", "error")
        return
    
    while True:
        ReporteView.mostrar_menu()
        opcion = ReporteView.obtener_opcion()
        
        if opcion == 1:
            # Reporte de pacientes
            exito, resultado = ReporteController.generar_reporte_pacientes()
            if exito:
                ReporteView.mostrar_reporte_pacientes(resultado)
                if ReporteView.confirmar_accion("¿Exportar este reporte a archivo de texto?"):
                    nombre_archivo = f"reporte_pacientes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    exito_export, mensaje = ReporteView.exportar_a_texto(resultado, nombre_archivo, 'pacientes')
                    ReporteView.mostrar_mensaje(mensaje, "success" if exito_export else "error")
            else:
                ReporteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 2:
            # Reporte de citas
            exito, resultado = ReporteController.generar_reporte_citas()
            if exito:
                ReporteView.mostrar_reporte_citas(resultado)
                if ReporteView.confirmar_accion("¿Exportar este reporte a archivo de texto?"):
                    nombre_archivo = f"reporte_citas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    exito_export, mensaje = ReporteView.exportar_a_texto(resultado, nombre_archivo, 'citas')
                    ReporteView.mostrar_mensaje(mensaje, "success" if exito_export else "error")
            else:
                ReporteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 3:
            # Reporte de personal
            exito, resultado = ReporteController.generar_reporte_personal()
            if exito:
                ReporteView.mostrar_reporte_personal(resultado)
                if ReporteView.confirmar_accion("¿Exportar este reporte a archivo de texto?"):
                    nombre_archivo = f"reporte_personal_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    exito_export, mensaje = ReporteView.exportar_a_texto(resultado, nombre_archivo, 'personal')
                    ReporteView.mostrar_mensaje(mensaje, "success" if exito_export else "error")
            else:
                ReporteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 4:
            # Reporte de estadísticas
            exito, resultado = ReporteController.generar_reporte_estadisticas()
            if exito:
                ReporteView.mostrar_reporte_estadisticas(resultado)
                if ReporteView.confirmar_accion("¿Exportar este reporte a archivo de texto?"):
                    nombre_archivo = f"reporte_estadisticas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    exito_export, mensaje = ReporteView.exportar_a_texto(resultado, nombre_archivo, 'estadisticas')
                    ReporteView.mostrar_mensaje(mensaje, "success" if exito_export else "error")
            else:
                ReporteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 5:
            # Reporte completo
            exito, resultado = ReporteController.generar_reporte_completo()
            if exito:
                ReporteView.mostrar_reporte_completo(resultado)
                if ReporteView.confirmar_accion("¿Exportar este reporte a archivo de texto?"):
                    nombre_archivo = f"reporte_completo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    exito_export, mensaje = ReporteView.exportar_a_texto(resultado, nombre_archivo, 'completo')
                    ReporteView.mostrar_mensaje(mensaje, "success" if exito_export else "error")
            else:
                ReporteView.mostrar_mensaje(resultado, "error")
        
        elif opcion == 6:
            # Volver al menú principal
            break
        
        else:
            ReporteView.mostrar_mensaje("Opción no válida", "error")

def main():
    print("🐾 INICIANDO SISTEMA VETERINARIA PSP")
    print("=" * 40)
    
    # Inicializar base de datos y controlador de usuarios
    init_db()
    usuario_controller = UsuarioController()
    
    while True:
        print("\n📋 MENÚ PRINCIPAL")
        print("=" * 25)
        print("1. Módulo de Usuarios")
        print("2. Módulo de Pacientes")
        print("3. Módulo de Personal Médico")
        print("4. Módulo de Citas")
        print("5. Módulo de Reportes")  # ← Nueva opción
        print("6. Salir")
        
        try:
            opcion = int(input("\nSelecciona una opción (1-6): ").strip())
            
            if opcion == 1:
                modulo_usuarios(usuario_controller)
            elif opcion == 2:
                modulo_pacientes(usuario_controller)
            elif opcion == 3:
                modulo_personal(usuario_controller)
            elif opcion == 4:
                modulo_citas(usuario_controller)
            elif opcion == 5:
                modulo_reportes(usuario_controller)
            elif opcion == 6:
                print("👋 ¡Hasta pronto!")
                break
            else:
                print("❌ Opción no válida")
                
        except ValueError:
            print("❌ Error: Debes ingresar un número")

if __name__ == "__main__":
    main()