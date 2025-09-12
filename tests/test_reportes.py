# tests/test_reportes.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from controllers.reporte_controller import ReporteController
from models.paciente_model import Paciente
from models.personal_model import PersonalMedico
from models.cita_model import Cita
from models.usuario_model import Usuario
from models.database import init_db

class TestReportes(unittest.TestCase):
    
    def setUp(self):
        """Configuración PSP para pruebas de reportes"""
        self.test_db = 'test_reportes.db'
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        import models.database
        self.original_db = models.database.DB_NAME
        models.database.DB_NAME = self.test_db
        init_db()
        
        # Crear datos de prueba PSP para reportes
        self.crear_datos_prueba()
    
    def tearDown(self):
        """Limpieza PSP después de pruebas"""
        import models.database
        models.database.DB_NAME = self.original_db
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def crear_datos_prueba(self):
        """Crear datos PSP para pruebas de reportes"""
        print("📊 Creando datos de prueba para reportes...")
        
        # Crear pacientes
        pacientes_data = [
            {"tipo_animal": "Perro", "raza": "Labrador", "nombre_mascota": "Max", 
             "sexo": "Macho", "peso": 25.5, "alimentacion": "Balanceado",
             "fecha_nacimiento": "2020-05-15", "nombre_propietario": "María González"},
            {"tipo_animal": "Gato", "raza": "Siamés", "nombre_mascota": "Luna", 
             "sexo": "Hembra", "peso": 4.2, "alimentacion": "Premium",
             "fecha_nacimiento": "2021-08-22", "nombre_propietario": "Carlos Rodríguez"},
            {"tipo_animal": "Perro", "raza": "Golden", "nombre_mascota": "Toby", 
             "sexo": "Macho", "peso": 28.0, "alimentacion": "Balanceado",
             "fecha_nacimiento": "2019-03-10", "nombre_propietario": "Ana Martínez"}
        ]
        
        for data in pacientes_data:
            paciente = Paciente(**data)
            paciente.guardar()
        
        # Crear personal médico
        personal_data = [
            {"nombre": "Dr. Juan Pérez", "especialidad": "Medicina General", "telefono": "555-1234"},
            {"nombre": "Dra. Ana García", "especialidad": "Cirugía", "telefono": "555-5678"},
            {"nombre": "Dr. Carlos López", "especialidad": "Dermatología", "telefono": "555-9012"}
        ]
        
        for data in personal_data:
            personal = PersonalMedico(**data)
            personal.guardar()
        
        # Crear usuario
        self.usuario = Usuario('report_user', 'test123', 'recepcion')
        self.usuario.guardar()
        
        # Crear algunas citas
        personal = PersonalMedico.obtener_todos()[0]
        paciente = Paciente.obtener_todos()[0]
        
        citas_data = [
            {"paciente_id": paciente.id, "personal_id": personal.id, 
             "usuario_id": self.usuario.id, "fecha_hora": "2024-01-15 10:00", 
             "motivo": "Consulta general", "estado": "completada", 
             "diagnostico": "Paciente en buen estado"},
            {"paciente_id": paciente.id, "personal_id": personal.id, 
             "usuario_id": self.usuario.id, "fecha_hora": "2024-01-16 11:00", 
             "motivo": "Vacunación", "estado": "programada"}
        ]
        
        for data in citas_data:
            cita = Cita(**data)
            cita.guardar()
    
    def test_reporte_pacientes_psp(self):
        """PSP-Test: Generación de reporte de pacientes"""
        print("🧪 PSP-Test: Reporte de pacientes")
        
        success, resultado = ReporteController.generar_reporte_pacientes()
        
        self.assertTrue(success, "El reporte de pacientes debería generarse exitosamente")
        self.assertIn('total_pacientes', resultado)
        self.assertIn('por_tipo_animal', resultado)
        self.assertIn('pacientes', resultado)
        
        print(f"📊 Total pacientes: {resultado['total_pacientes']}")
        print(f"🐕 Por tipo animal: {resultado['por_tipo_animal']}")
    
    def test_reporte_citas_psp(self):
        """PSP-Test: Generación de reporte de citas"""
        print("🧪 PSP-Test: Reporte de citas")
        
        success, resultado = ReporteController.generar_reporte_citas()
        
        self.assertTrue(success, "El reporte de citas debería generarse exitosamente")
        self.assertIn('total_citas', resultado)
        self.assertIn('programadas', resultado)
        self.assertIn('completadas', resultado)
        self.assertIn('citas', resultado)
        
        print(f"📅 Total citas: {resultado['total_citas']}")
        print(f"✅ Citas completadas: {resultado['completadas']}")
        print(f"⏰ Citas programadas: {resultado['programadas']}")
    
    def test_reporte_personal_psp(self):
        """PSP-Test: Generación de reporte de personal"""
        print("🧪 PSP-Test: Reporte de personal")
        
        success, resultado = ReporteController.generar_reporte_personal()
        
        self.assertTrue(success, "El reporte de personal debería generarse exitosamente")
        self.assertIn('total_personal', resultado)
        self.assertIn('activos', resultado)
        self.assertIn('inactivos', resultado)
        self.assertIn('personal', resultado)
        
        print(f"👨‍⚕️ Total personal: {resultado['total_personal']}")
        print(f"✅ Personal activo: {resultado['activos']}")
    
    def test_reporte_estadisticas_psp(self):
        """PSP-Test: Generación de reporte de estadísticas"""
        print("🧪 PSP-Test: Reporte de estadísticas")
        
        success, resultado = ReporteController.generar_reporte_estadisticas()
        
        self.assertTrue(success, "El reporte de estadísticas debería generarse exitosamente")
        self.assertIn('total_pacientes', resultado)
        self.assertIn('total_citas', resultado)
        self.assertIn('total_personal', resultado)
        self.assertIn('citas_mes_actual', resultado)
        
        print(f"📈 Estadísticas generadas:")
        print(f"   Pacientes: {resultado['total_pacientes']}")
        print(f"   Citas: {resultado['total_citas']}")
        print(f"   Personal: {resultado['total_personal']}")
    
    def test_reporte_completo_psp(self):
        """PSP-Test: Generación de reporte completo"""
        print("🧪 PSP-Test: Reporte completo")
        
        success, resultado = ReporteController.generar_reporte_completo()
        
        self.assertTrue(success, "El reporte completo debería generarse exitosamente")
        self.assertIn('pacientes', resultado)
        self.assertIn('citas', resultado)
        self.assertIn('personal', resultado)
        self.assertIn('estadisticas', resultado)
        
        print("📘 Reporte completo generado exitosamente")
        print(f"   Secciones: {list(resultado.keys())}")

if __name__ == '__main__':
    unittest.main(verbosity=2)