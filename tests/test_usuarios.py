# tests/test_usuarios.py
import unittest
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.usuario_model import Usuario
from models.database import init_db

class TestUsuarios(unittest.TestCase):
    
    def setUp(self):
        """Configuración PSP para pruebas de usuarios"""
        self.test_db = 'test_usuarios.db'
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
    
    def test_autenticacion_admin_psp(self):
        """PSP-Test: Autenticación de usuario admin"""
        print("🧪 PSP-Test: Autenticación admin")
        
        usuario = Usuario.autenticar('admin', 'admin123')
        self.assertIsNotNone(usuario)
        self.assertEqual(usuario.username, 'admin')
        self.assertEqual(usuario.nivel, 'admin')
    
    def test_permisos_usuarios_psp(self):
        """PSP-Test: Sistema de permisos de usuarios"""
        print("🧪 PSP-Test: Sistema de permisos")
        
        # Crear usuarios de prueba
        admin_user = Usuario('admin_test', 'test123', 'admin')
        vet_user = Usuario('vet_test', 'test123', 'veterinario')
        recep_user = Usuario('recep_test', 'test123', 'recepcion')
        
        # Verificar permisos
        self.assertTrue(admin_user.tiene_permiso('admin'))
        self.assertTrue(admin_user.tiene_permiso('veterinario'))
        self.assertTrue(admin_user.tiene_permiso('recepcion'))
        
        self.assertTrue(vet_user.tiene_permiso('veterinario'))
        self.assertTrue(vet_user.tiene_permiso('recepcion'))
        self.assertFalse(vet_user.tiene_permiso('admin'))
        
        self.assertTrue(recep_user.tiene_permiso('recepcion'))
        self.assertFalse(recep_user.tiene_permiso('veterinario'))
        self.assertFalse(recep_user.tiene_permiso('admin'))

if __name__ == '__main__':
    unittest.main(verbosity=2)