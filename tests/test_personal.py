# tests/test_personal.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.personal_model import PersonalMedico
from models.database import init_db

class TestPersonal(unittest.TestCase):
    
    def setUp(self):
        """Configuración PSP para pruebas de personal"""
        self.test_db = 'test_personal.db'
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        import models.database
        self.original_db = models.database.DB_NAME
        models.database.DB_NAME = self.test_db
        init_db()
    
    def tearDown(self):
        """Limpieza PSP después de pruebas"""
        import models.database
        models.database.DB_NAME = self.original_db
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def test_crear_personal_psp(self):
        """PSP-Test: Creación de personal médico"""
        print("🧪 PSP-Test: Creación de personal")
        
        personal = PersonalMedico(
            nombre="Dr. Juan Pérez",
            especialidad="Medicina General",
            telefono="555-1234"
        )
        
        result = personal.guardar()
        self.assertTrue(result)
        self.assertIsNotNone(personal.id)
        self.assertTrue(personal.activo)
    
    def test_estado_personal_psp(self):
        """PSP-Test: Cambio de estado de personal"""
        print("🧪 PSP-Test: Estado de personal")
        
        personal = PersonalMedico(
            nombre="Dra. Ana García",
            especialidad="Cirugía",
            telefono="555-5678"
        )
        personal.guardar()
        
        # Desactivar
        result_desactivar = personal.desactivar()
        self.assertTrue(result_desactivar)
        self.assertFalse(personal.activo)
        
        # Reactivar
        result_activar = personal.activar()
        self.assertTrue(result_activar)
        self.assertTrue(personal.activo)

if __name__ == '__main__':
    unittest.main(verbosity=2)