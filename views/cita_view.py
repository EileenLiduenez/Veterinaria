# views/cita_view.py
from datetime import datetime

class CitaView:
    @staticmethod
    def mostrar_menu():
        """Muestra el menú de citas"""
        print("\n📅 MÓDULO DE CITAS")
        print("=" * 30)
        print("1. Programar nueva cita")
        print("2. Listar todas las citas")
        print("3. Buscar citas por fecha")
        print("4. Buscar citas por paciente")
        print("5. Completar cita (diagnóstico)")
        print("6. Cancelar cita")
        print("7. Volver al menú principal")
        print("=" * 30)
    
    @staticmethod
    def obtener_opcion():
        """Obtiene la opción del usuario"""
        try:
            opcion = input("\nSelecciona una opción (1-7): ").strip()
            return int(opcion)
        except ValueError:
            return -1
    
    @staticmethod
    def obtener_datos_cita(pacientes, personal):
        """Solicita datos para nueva cita"""
        print("\n📅 PROGRAMAR NUEVA CITA")
        print("=" * 30)
        
        try:
            # Mostrar pacientes disponibles
            print("\n📋 PACIENTES DISPONIBLES:")
            for i, paciente in enumerate(pacientes, 1):
                print(f"{i}. {paciente.nombre_mascota} - Dueño: {paciente.nombre_propietario}")
            
            pac_index = int(input("\nSelecciona el número del paciente: ")) - 1
            if pac_index < 0 or pac_index >= len(pacientes):
                print("❌ Selección inválida")
                return None
            
            # Mostrar personal disponible
            print("\n👨‍⚕️ PERSONAL MÉDICO DISPONIBLE:")
            for i, pers in enumerate(personal, 1):
                print(f"{i}. {pers.nombre} - {pers.especialidad}")
            
            pers_index = int(input("\nSelecciona el número del personal médico: ")) - 1
            if pers_index < 0 or pers_index >= len(personal):
                print("❌ Selección inválida")
                return None
            
            # Solicitar fecha y hora
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            hora = input("Hora (HH:MM): ").strip()
            fecha_hora = f"{fecha} {hora}"
            
            # Validar formato de fecha
            try:
                datetime.strptime(fecha_hora, '%Y-%m-%d %H:%M')
            except ValueError:
                print("❌ Formato de fecha/hora inválido. Use YYYY-MM-DD HH:MM")
                return None
            
            motivo = input("Motivo de la cita: ").strip()
            
            return {
                'paciente_id': pacientes[pac_index].id,
                'personal_id': personal[pers_index].id,
                'fecha_hora': fecha_hora,
                'motivo': motivo
            }
            
        except ValueError:
            print("❌ Error: Debes ingresar números válidos")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    @staticmethod
    def mostrar_cita(cita):
        """Muestra información de una cita"""
        if cita:
            print(f"\n📋 CITA #{cita.id}")
            print("=" * 40)
            print(f"📅 Fecha/Hora: {cita.fecha_hora}")
            print(f"🐾 Paciente: {getattr(cita, 'nombre_mascota', 'N/A')}")
            print(f"👨‍⚕️ Médico: {getattr(cita, 'nombre_personal', 'N/A')}")
            print(f"📝 Motivo: {cita.motivo}")
            print(f"🏥 Estado: {cita.estado.upper()}")
            if cita.diagnostico:
                print(f"💊 Diagnóstico: {cita.diagnostico}")
            print("=" * 40)
        else:
            print("❌ Cita no encontrada")
    
    @staticmethod
    def mostrar_lista_citas(citas, titulo="CITAS"):
        """Muestra una lista de citas"""
        if not citas:
            print(f"\n📭 No hay {titulo.lower()}")
            return
        
        print(f"\n📅 {titulo.upper()} ({len(citas)} encontradas)")
        print("=" * 70)
        
        for i, cita in enumerate(citas, 1):
            estado_icon = "✅" if cita.estado == "completada" else "⏰" if cita.estado == "programada" else "❌"
            print(f"{i}. {estado_icon} {cita.fecha_hora}")
            print(f"   🐾 {getattr(cita, 'nombre_mascota', 'N/A')}")
            print(f"   👨‍⚕️ {getattr(cita, 'nombre_personal', 'N/A')}")
            print(f"   📝 {cita.motivo}")
            print(f"   🏥 Estado: {cita.estado}")
            print("-" * 70)
    
    @staticmethod
    def solicitar_id_cita():
        """Solicita ID de la cita"""
        try:
            cita_id = input("\nIngresa el ID de la cita: ").strip()
            return int(cita_id)
        except ValueError:
            print("❌ Error: El ID debe ser un número")
            return None
    
    @staticmethod
    def solicitar_fecha():
        """Solicita fecha para búsqueda"""
        fecha = input("\nIngresa la fecha a buscar (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(fecha, '%Y-%m-%d')
            return fecha
        except ValueError:
            print("❌ Formato de fecha inválido. Use YYYY-MM-DD")
            return None
    
    @staticmethod
    def solicitar_diagnostico():
        """Solicita diagnóstico para cita completada"""
        return input("\nIngresa el diagnóstico: ").strip()
    
    @staticmethod
    def confirmar_accion(mensaje):
        """Solicita confirmación para una acción"""
        respuesta = input(f"\n{mensaje} (s/n): ").strip().lower()
        return respuesta in ['s', 'si', 'sí', 'yes', 'y']
    
    @staticmethod
    def mostrar_mensaje(mensaje, tipo="info"):
        """Muestra mensajes al usuario"""
        iconos = {"error": "❌", "success": "✅", "info": "ℹ️ ", "warning": "⚠️ "}
        print(f"{iconos.get(tipo, 'ℹ️ ')} {mensaje}")