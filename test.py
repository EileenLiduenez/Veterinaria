# tests.py (versión corregida)
from models.database import init_db, get_db_connection, get_db_stats
from models.paciente_model import Paciente
from models.usuario_model import Usuario
from models.personal_model import PersonalMedico
from models.cita_model import Cita

def test_database():
    """Prueba la conexión y estructura de la base de datos"""
    print("🧪 TEST: Base de datos")
    print("=" * 40)
    
    try:
        init_db()
        stats = get_db_stats()
        print(f"✅ Base de datos OK - Tablas: {len(stats)}")
        for tabla, registros in stats.items():
            if tabla != 'tamaño':
                print(f"   {tabla}: {registros} registros")
        return True
    except Exception as e:
        print(f"❌ Error en base de datos: {e}")
        return False

def test_usuarios():
    """Prueba el módulo de usuarios"""
    print("\n🧪 TEST: Módulo de usuarios")
    print("=" * 40)
    
    try:
        # Test de autenticación
        usuario = Usuario.autenticar('admin', 'admin123')
        if usuario and usuario.username == 'admin':
            print("✅ Autenticación admin OK")
        else:
            print("❌ Error en autenticación admin")
            return False
        
        # Test de conteo
        total_usuarios = Usuario.contar()
        print(f"✅ Conteo de usuarios OK: {total_usuarios} usuarios")
        
        return True
    except Exception as e:
        print(f"❌ Error en módulo de usuarios: {e}")
        return False

def test_pacientes():
    """Prueba el módulo de pacientes"""
    print("\n🧪 TEST: Módulo de pacientes")
    print("=" * 40)
    
    try:
        # Test de conteo
        total_pacientes = Paciente.contar()
        print(f"✅ Conteo de pacientes OK: {total_pacientes} pacientes")
        
        # Test de obtención
        pacientes = Paciente.obtener_todos()
        print(f"✅ Obtención de pacientes OK: {len(pacientes)} pacientes")
        
        return True
    except Exception as e:
        print(f"❌ Error en módulo de pacientes: {e}")
        return False

def test_personal():
    """Prueba el módulo de personal médico"""
    print("\n🧪 TEST: Módulo de personal médico")
    print("=" * 40)
    
    try:
        # Test de conteo
        total_personal = PersonalMedico.contar()
        print(f"✅ Conteo de personal OK: {total_personal} miembros")
        
        # Test de obtención
        personal = PersonalMedico.obtener_todos()
        print(f"✅ Obtención de personal OK: {len(personal)} miembros")
        
        return True
    except Exception as e:
        print(f"❌ Error en módulo de personal: {e}")
        return False

def test_citas():
    """Prueba el módulo de citas"""
    print("\n🧪 TEST: Módulo de citas")
    print("=" * 40)  # ← ESTA LÍNEA ESTABA MAL
    
    try:
        # Test de conteo
        total_citas = Cita.contar_por_estado()
        print(f"✅ Conteo de citas OK: {total_citas} citas")
        
        # Test de obtención
        citas = Cita.obtener_todas()
        print(f"✅ Obtención de citas OK: {len(citas)} citas")
        
        return True
    except Exception as e:
        print(f"❌ Error en módulo de citas: {e}")
        return False

def run_all_tests():
    """Ejecuta todas las pruebas"""
    print("🐾 EJECUTANDO PRUEBAS DEL SISTEMA VETERINARIO")
    print("=" * 50)
    
    tests = [
        test_database,
        test_usuarios,
        test_pacientes,
        test_personal,
        test_citas
    ]
    
    resultados = []
    for test in tests:
        try:
            resultado = test()
            resultados.append(resultado)
        except Exception as e:
            print(f"❌ Error ejecutando test: {e}")
            resultados.append(False)
    
    print("\n📊 RESULTADOS DE PRUEBAS:")
    print("=" * 30)
    exitos = sum(resultados)
    total = len(resultados)
    
    print(f"Pruebas exitosas: {exitos}/{total}")
    
    if exitos == total:
        print("🎉 ¡TODAS LAS PRUEBAS PASARON!")
        return True
    else:
        print("⚠️  Algunas pruebas fallaron")
        return False

if __name__ == "__main__":
    run_all_tests()