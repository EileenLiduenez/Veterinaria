# views/paciente_view.py
class PacienteView:
    @staticmethod
    def mostrar_menu():
        """Muestra el menú de opciones para pacientes"""
        print("\n🐾 MÓDULO DE PACIENTES")
        print("=" * 30)
        print("1. Registrar nuevo paciente")
        print("2. Listar todos los pacientes")
        print("3. Buscar paciente por ID")
        print("4. Volver al menú principal")
        print("=" * 30)
    
    @staticmethod
    def obtener_opcion():
        """Obtiene la opción del usuario"""
        try:
            opcion = input("\nSelecciona una opción (1-4): ").strip()
            return int(opcion)
        except ValueError:
            return -1
    
    @staticmethod
    def obtener_datos_paciente():
        """Solicita al usuario los datos del paciente"""
        print("\n📝 REGISTRAR NUEVO PACIENTE")
        print("=" * 30)
        
        try:
            tipo_animal = input("Tipo de animal (Perro, Gato, etc.): ").strip()
            raza = input("Raza: ").strip()
            nombre_mascota = input("Nombre de la mascota: ").strip()
            sexo = input("Sexo (Macho/Hembra): ").strip()
            peso = float(input("Peso (kg): ").strip())
            alimentacion = input("Tipo de alimentación: ").strip()
            fecha_nacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ").strip()
            nombre_propietario = input("Nombre del propietario: ").strip()
            
            return {
                'tipo_animal': tipo_animal,
                'raza': raza,
                'nombre_mascota': nombre_mascota,
                'sexo': sexo,
                'peso': peso,
                'alimentacion': alimentacion,
                'fecha_nacimiento': fecha_nacimiento,
                'nombre_propietario': nombre_propietario
            }
            
        except ValueError:
            print("❌ Error: El peso debe ser un número válido")
            return None
    
    @staticmethod
    def mostrar_paciente(paciente):
        """Muestra la información de un paciente"""
        if paciente:
            print("\n📋 INFORMACIÓN DEL PACIENTE")
            print("=" * 40)
            print(f"ID: {paciente.id}")
            print(f"Nombre: {paciente.nombre_mascota}")
            print(f"Tipo: {paciente.tipo_animal} - {paciente.raza}")
            print(f"Sexo: {paciente.sexo} | Peso: {paciente.peso} kg")
            print(f"Fecha nacimiento: {paciente.fecha_nacimiento}")
            print(f"Alimentación: {paciente.alimentacion}")
            print(f"Propietario: {paciente.nombre_propietario}")
        else:
            print("❌ Paciente no encontrado")
    
    @staticmethod
    def mostrar_lista_pacientes(pacientes):
        """Muestra una lista de pacientes"""
        if not pacientes:
            print("\n📭 No hay pacientes registrados")
            return
        
        print(f"\n📋 LISTA DE PACIENTES ({len(pacientes)} encontrados)")
        print("=" * 60)
        
        for paciente in pacientes:
            print(f"ID: {paciente.id} | {paciente.nombre_mascota} ({paciente.tipo_animal})")
            print(f"   Dueño: {paciente.nombre_propietario}")
            print(f"   Raza: {paciente.raza} | Peso: {paciente.peso} kg")
            print("-" * 60)
    
    @staticmethod
    def solicitar_id_paciente():
        """Solicita al usuario el ID de un paciente"""
        try:
            paciente_id = input("\nIngresa el ID del paciente: ").strip()
            return int(paciente_id)
        except ValueError:
            print("❌ Error: El ID debe ser un número válido")
            return None
    
    @staticmethod
    def mostrar_mensaje(mensaje, tipo="info"):
        """Muestra mensajes al usuario"""
        if tipo == "error":
            print(f"❌ {mensaje}")
        elif tipo == "success":
            print(f"✅ {mensaje}")
        else:
            print(f"ℹ️  {mensaje}")