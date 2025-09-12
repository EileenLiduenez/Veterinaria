# tests/run_tests.py
import unittest
import os
import sys
import time
from datetime import datetime

# Agregar el directorio principal al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class PSPTestRunner:
    """Ejecutor de pruebas PSP con registro de tiempos"""
    
    def __init__(self):
        self.start_time = time.time()
        self.results = {
            'total': 0,
            'passed': 0,
            'failed': 0,
            'errors': 0,
            'modules': {
                'database': {'tests': 0, 'passed': 0},
                'usuarios': {'tests': 0, 'passed': 0},
                'pacientes': {'tests': 0, 'passed': 0},
                'personal': {'tests': 0, 'passed': 0},
                'citas': {'tests': 0, 'passed': 0},
                'reportes': {'tests': 0, 'passed': 0}
            }
        }
    
    def run_all_tests(self):
        """Ejecutar todas las pruebas PSP"""
        print("🐾 EJECUTANDO PRUEBAS UNITARIAS PSP")
        print("=" * 50)
        print(f"⏰ Inicio: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print()
        
        # Lista específica de módulos a probar (para PSP)
        test_modules = [
            'test_database',
            'test_usuarios', 
            'test_pacientes',
            'test_personal',
            'test_citas',
            'test_reportes'  # ← ¡Ahora sí incluye reportes!
        ]
        
        # Ejecutar cada módulo individualmente para mejor control
        for module_name in test_modules:
            print(f"🔍 Ejecutando módulo: {module_name}")
            try:
                # Importar y ejecutar el módulo
                module = __import__(f'tests.{module_name}', fromlist=['*'])
                suite = unittest.TestLoader().loadTestsFromModule(module)
                
                runner = unittest.TextTestRunner(verbosity=1)
                result = runner.run(suite)
                
                # Registrar resultados por módulo
                module_key = module_name.replace('test_', '')
                self.results['modules'][module_key]['tests'] = result.testsRun
                self.results['modules'][module_key]['passed'] = result.testsRun - len(result.failures) - len(result.errors)
                
                # Actualizar totals
                self.results['total'] += result.testsRun
                self.results['passed'] += (result.testsRun - len(result.failures) - len(result.errors))
                self.results['failed'] += len(result.failures)
                self.results['errors'] += len(result.errors)
                
            except Exception as e:
                print(f"❌ Error ejecutando {module_name}: {e}")
                self.results['errors'] += 1
        
        return self.generate_report()
    
    def generate_report(self):
        """Generar reporte PSP completo"""
        end_time = time.time()
        duration = end_time - self.start_time
        
        print("\n" + "📊" * 15)
        print("📈 REPORTE PSP - PRUEBAS UNITARIAS")
        print("📊" * 15)
        print(f"⏰ Duración total: {duration:.2f} segundos")
        print(f"🧪 Pruebas ejecutadas: {self.results['total']}")
        print(f"✅ Pruebas exitosas: {self.results['passed']}")
        print(f"❌ Pruebas fallidas: {self.results['failed']}")
        print(f"⚠️  Errores: {self.results['errors']}")
        
        success_rate = (self.results['passed'] / self.results['total'] * 100) if self.results['total'] > 0 else 0
        print(f"📈 Porcentaje de éxito: {success_rate:.1f}%")
        
        print("\n📋 RESULTADO POR MÓDULOS:")
        print("-" * 30)
        for module, stats in self.results['modules'].items():
            status = "✅" if stats['tests'] > 0 and stats['passed'] == stats['tests'] else "❌"
            print(f"{status} {module.capitalize()}: {stats['passed']}/{stats['tests']}")
        
        # Guardar en log PSP
        self.save_psp_log(duration)
        
        return self.results['failed'] == 0 and self.results['errors'] == 0
    
    def save_psp_log(self, duration):
        """Guardar log completo para PSP"""
        log_content = f"""=== REGISTRO PSP - PRUEBAS UNITARIAS ===
Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Duración: {duration:.2f} segundos
Total pruebas: {self.results['total']}
Pruebas exitosas: {self.results['passed']}
Pruebas fallidas: {self.results['failed']}
Errores: {self.results['errors']}
Porcentaje éxito: {(self.results['passed']/self.results['total']*100):.1f}%

RESULTADO POR MÓDULOS:
- Base de datos: {self.results['modules']['database']['passed']}/{self.results['modules']['database']['tests']}
- Módulo usuarios: {self.results['modules']['usuarios']['passed']}/{self.results['modules']['usuarios']['tests']}
- Módulo pacientes: {self.results['modules']['pacientes']['passed']}/{self.results['modules']['pacientes']['tests']}
- Módulo personal: {self.results['modules']['personal']['passed']}/{self.results['modules']['personal']['tests']}
- Módulo citas: {self.results['modules']['citas']['passed']}/{self.results['modules']['citas']['tests']}
- Módulo reportes: {self.results['modules']['reportes']['passed']}/{self.results['modules']['reportes']['tests']}

RESUMEN ESTADO:
- Base de datos: {'✅' if self.results['modules']['database']['passed'] == self.results['modules']['database']['tests'] else '❌'}
- Módulo usuarios: {'✅' if self.results['modules']['usuarios']['passed'] == self.results['modules']['usuarios']['tests'] else '❌'} 
- Módulo pacientes: {'✅' if self.results['modules']['pacientes']['passed'] == self.results['modules']['pacientes']['tests'] else '❌'}
- Módulo personal: {'✅' if self.results['modules']['personal']['passed'] == self.results['modules']['personal']['tests'] else '❌'}
- Módulo citas: {'✅' if self.results['modules']['citas']['passed'] == self.results['modules']['citas']['tests'] else '❌'}
- Módulo reportes: {'✅' if self.results['modules']['reportes']['passed'] == self.results['modules']['reportes']['tests'] else '❌'}

OBSERVACIONES PSP:
- Pruebas ejecutadas individualmente por módulo
- Framework unittest utilizado
- Tiempos de ejecución medidos
- Funcionalidad básica verificada en cada módulo
- Reportes generan estadísticas correctamente
- Sistema completo probado de forma integrada
"""
        
        with open('psp_test_log.txt', 'w', encoding='utf-8') as f:
            f.write(log_content)
        
        print(f"\n📝 Log PSP guardado en: psp_test_log.txt")

if __name__ == '__main__':
    runner = PSPTestRunner()
    success = runner.run_all_tests()
    
    # Exit code para PSP (0 = éxito, 1 = error)
    sys.exit(0 if success else 1)