# tests/test_database.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.database import init_db, get_db_connection, get_db_stats, backup_db

class TestDatabase(unittest.TestCase):
    
    def setUp(self):
        """Configuración antes de cada prueba - PSP"""
        self.test_db = 'test_veterinaria.db'
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        # Configurar DB de prueba para PSP
        import models.database
        self.original_db = models.database.DB_NAME
        models.database.DB_NAME = self.test_db
    
    def tearDown(self):
        """Limpieza después de cada prueba - PSP"""
        import models.database
        models.database.DB_NAME = self.original_db
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
    
    def test_init_database_psp(self):
        """PSP-Test: Inicialización de base de datos"""
        print("🧪 PSP-Test: Inicialización de BD")
        
        init_db()
        self.assertTrue(os.path.exists(self.test_db))
        
        # Verificar tablas creadas
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tablas = [table[0] for table in cursor.fetchall()]
        conn.close()
        
        tablas_esperadas = ['usuarios', 'pacientes', 'personal_medico', 'citas']
        for tabla in tablas_esperadas:
            self.assertIn(tabla, tablas, f"Tabla {tabla} no encontrada")
    
    def test_database_stats_psp(self):
        """PSP-Test: Estadísticas de base de datos"""
        print("🧪 PSP-Test: Estadísticas de BD")
        
        init_db()
        stats = get_db_stats()
        
        self.assertIsInstance(stats, dict)
        self.assertIn('usuarios', stats)
        self.assertIn('pacientes', stats)

if __name__ == '__main__':
    unittest.main(verbosity=2)