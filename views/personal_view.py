# views/personal_view.py
class PersonalView:
    @staticmethod
    def mostrar_menu():
        """Muestra el menú de personal médico"""
        print("\n👨‍⚕️ MÓDULO DE PERSONAL MÉDICO")
        print("=" * 40)
        print("1. Registrar nuevo personal")
        print("2. Listar personal activo")
        print("3. Listar todo el personal")
        print("4. Buscar por especialidad")
        print("5. Desactivar/Activar personal")
        print("6. Eliminar personal")
        print("7. Volver al menú principal")
        print("=" * 40)
    
    @staticmethod
    def obtener_opcion():
        """Obtiene la opción del usuario"""
        try:
            opcion = input("\nSelecciona una opción (1-7): ").strip()
            return int(opcion)
        except ValueError:
            return -1
    
    @staticmethod
    def obtener_datos_personal():
        """Solicita datos para nuevo personal médico"""
        print("\n👨‍⚕️ REGISTRAR NUEVO PERSONAL MÉDICO")
        print("=" * 40)
        
        try:
            nombre = input("Nombre completo: ").strip()
            especialidad = input("Especialidad: ").strip()
            telefono = input("Teléfono: ").strip()
            
            return {
                'nombre': nombre,
                'especialidad': especialidad,
                'telefono': telefono
            }
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    @staticmethod
    def mostrar_personal(personal):
        """Muestra información de un miembro del personal"""
        if personal:
            status = "✅ Activo" if personal.activo else "❌ Inactivo"
            print(f"\n📋 INFORMACIÓN DEL PERSONAL (ID: {personal.id})")
            print("=" * 40)
            print(f"Nombre: {personal.nombre}")
            print(f"Especialidad: {personal.especialidad}")
            print(f"Teléfono: {personal.telefono}")
            print(f"Estado: {status}")
        else:
            print("❌ Personal no encontrado")
    
    @staticmethod
    def mostrar_lista_personal(personal_list, titulo="PERSONAL MÉDICO"):
        """Muestra una lista de personal médico"""
        if not personal_list:
            print(f"\n📭 No hay personal en la lista: {titulo}")
            return
        
        print(f"\n👨‍⚕️ {titulo.upper()} ({len(personal_list)} encontrados)")
        print("=" * 60)
        
        for i, personal in enumerate(personal_list, 1):
            status = "✅" if personal.activo else "❌"
            print(f"{i}. {status} {personal.nombre}")
            print(f"   Especialidad: {personal.especialidad}")
            print(f"   Teléfono: {personal.telefono}")
            print("-" * 60)
    
    @staticmethod
    def solicitar_id_personal():
        """Solicita ID del personal"""
        try:
            personal_id = input("\nIngresa el ID del personal: ").strip()
            return int(personal_id)
        except ValueError:
            print("❌ Error: El ID debe ser un número")
            return None
    
    @staticmethod
    def solicitar_especialidad():
        """Solicita especialidad para búsqueda"""
        return input("\nIngresa la especialidad a buscar: ").strip()
    
    @staticmethod
    def confirmar_accion(mensaje):
        """Solicita confirmación para una acción"""
        respuesta = input(f"\n{mensaje} (s/n): ").strip().lower()
        return respuesta in ['s', 'si', 'sí', 'yes', 'y']
    
    # En views/personal_view.py, actualizar el mensaje de error
    @staticmethod
    def mostrar_mensaje(mensaje, tipo="info"):
        """Muestra mensajes al usuario"""
        iconos = {"error": "❌", "success": "✅", "info": "ℹ️ ", "warning": "⚠️ "}
        print(f"{iconos.get(tipo, 'ℹ️ ')} {mensaje}")