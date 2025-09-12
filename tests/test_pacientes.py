# tests/test_pacientes.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.paciente_model import Paciente
from models.database import init_db

class TestPacientes(unittest.TestCase):
    
    def setUp(self):
        """Configuración PSP para pruebas de pacientes"""
        self.test_db = 'test_pacientes.db'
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
    
    def test_crear_paciente_psp(self):
        """PSP-Test: Creación de paciente"""
        print("🧪 PSP-Test: Creación de paciente")
        
        paciente = Paciente(
            tipo_animal="Perro",
            raza="Labrador",
            nombre_mascota="Max",
            sexo="Macho",
            peso=25.5,
            alimentacion="Balanceado",
            fecha_nacimiento="2020-05-15",
            nombre_propietario="María González"
        )
        
        result = paciente.guardar()
        self.assertTrue(result)
        self.assertIsNotNone(paciente.id)
    
    def test_contar_pacientes_psp(self):
        """PSP-Test: Conteo de pacientes"""
        print("🧪 PSP-Test: Conteo de pacientes")
        
        count_inicial = Paciente.contar()
        
        # Crear paciente de prueba
        paciente = Paciente(
            tipo_animal="Gato",
            raza="Siamés",
            nombre_mascota="Luna",
            sexo="Hembra",
            peso=4.2,
            alimentacion="Premium",
            fecha_nacimiento="2021-08-22",
            nombre_propietario="Carlos Rodríguez"
        )
        paciente.guardar()
        
        count_final = Paciente.contar()
        self.assertEqual(count_final, count_inicial + 1)

if __name__ == '__main__':
    unittest.main(verbosity=2)