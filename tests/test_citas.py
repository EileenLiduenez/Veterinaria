# tests/test_citas.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.cita_model import Cita
from models.paciente_model import Paciente
from models.personal_model import PersonalMedico
from models.usuario_model import Usuario
from models.database import init_db

class TestCitas(unittest.TestCase):
    
    def setUp(self):
        """Configuración PSP para pruebas de citas"""
        self.test_db = 'test_citas.db'
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        import models.database
        self.original_db = models.database.DB_NAME
        models.database.DB_NAME = self.test_db
        init_db()
        
        # Crear datos de prueba PSP
        self.crear_datos_prueba()
    
    def tearDown(self):
        """Limpieza PSP después de pruebas"""
        import models.database
        models.database.DB_NAME = self.original_db
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def crear_datos_prueba(self):
        """Crear datos PSP para pruebas"""
        self.paciente = Paciente(
            tipo_animal="Perro", raza="Labrador", nombre_mascota="Max",
            sexo="Macho", peso=25.5, alimentacion="Balanceado",
            fecha_nacimiento="2020-05-15", nombre_propietario="María González"
        )
        self.paciente.guardar()
        
        self.personal = PersonalMedico(
            nombre="Dr. Juan Pérez",
            especialidad="Medicina General",
            telefono="555-1234"
        )
        self.personal.guardar()
        
        self.usuario = Usuario('test_user', 'test123', 'recepcion')
        self.usuario.guardar()
    
    def test_crear_cita_psp(self):
        """PSP-Test: Creación de cita"""
        print("🧪 PSP-Test: Creación de cita")
        
        cita = Cita(
            paciente_id=self.paciente.id,
            personal_id=self.personal.id,
            usuario_id=self.usuario.id,
            fecha_hora="2024-01-15 10:00",
            motivo="Consulta general"
        )
        
        result = cita.guardar()
        self.assertTrue(result)
        self.assertIsNotNone(cita.id)
        self.assertEqual(cita.estado, "programada")
    
    def test_completar_cita_psp(self):
        """PSP-Test: Completar cita con diagnóstico"""
        print("🧪 PSP-Test: Completar cita")
        
        cita = Cita(
            paciente_id=self.paciente.id,
            personal_id=self.personal.id,
            usuario_id=self.usuario.id,
            fecha_hora="2024-01-15 11:00",
            motivo="Vacunación"
        )
        cita.guardar()
        
        result = cita.completar("Vacuna antirrábica aplicada")
        self.assertTrue(result)
        self.assertEqual(cita.estado, "completada")
        self.assertEqual(cita.diagnostico, "Vacuna antirrábica aplicada")

if __name__ == '__main__':
    unittest.main(verbosity=2)