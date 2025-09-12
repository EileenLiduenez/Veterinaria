# views/usuario_view.py
class UsuarioView:
    @staticmethod
    def mostrar_menu_usuarios():
        """Muestra el menú de administración de usuarios"""
        print("\n👤 MÓDULO DE USUARIOS")
        print("=" * 30)
        print("1. Iniciar sesión")
        print("2. Crear nuevo usuario")
        print("3. Listar usuarios")
        print("4. Volver al menú principal")
        print("=" * 30)
    
    @staticmethod
    def obtener_credenciales():
        """Solicita credenciales al usuario"""
        print("\n🔐 INICIAR SESIÓN")
        print("=" * 20)
        username = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()
        return username, password
    
    @staticmethod
    def obtener_datos_usuario():
        """Solicita datos para crear nuevo usuario"""
        print("\n👤 CREAR NUEVO USUARIO")
        print("=" * 25)
        
        username = input("Nombre de usuario: ").strip()
        password = input("Contraseña: ").strip()
        
        print("\nNiveles disponibles:")
        print("1. Recepcion (mínimos privilegios)")
        print("2. Veterinario")
        print("3. Administrador")
        
        try:
            opcion = int(input("Selecciona nivel (1-3): ").strip())
            niveles = {1: 'recepcion', 2: 'veterinario', 3: 'admin'}
            nivel = niveles.get(opcion, 'recepcion')
            
            return {
                'username': username,
                'password': password,
                'nivel': nivel
            }
            
        except ValueError:
            print("❌ Opción no válida")
            return None
    
    @staticmethod
    def mostrar_lista_usuarios(usuarios):
        """Muestra lista de usuarios"""
        if not usuarios:
            print("\n📭 No hay usuarios registrados")
            return
        
        print(f"\n👥 LISTA DE USUARIOS ({len(usuarios)})")
        print("=" * 50)
        
        for usuario in usuarios:
            print(f"ID: {usuario.id} | Usuario: {usuario.username}")
            print(f"   Nivel: {usuario.nivel}")
            print("-" * 50)
    
    @staticmethod
    def mostrar_mensaje(mensaje, tipo="info"):
        """Muestra mensajes al usuario"""
        iconos = {"error": "❌", "success": "✅", "info": "ℹ️ "}
        print(f"{iconos.get(tipo, 'ℹ️ ')} {mensaje}")
    
    @staticmethod
    def bienvenida_usuario(usuario):
        """Mensaje de bienvenida personalizado"""
        print(f"\n🎉 ¡Bienvenido/a, {usuario.username}!")
        print(f"   Nivel de acceso: {usuario.nivel}")
        print("=" * 30)