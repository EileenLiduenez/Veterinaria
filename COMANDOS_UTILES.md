# COMANDOS ÚTILES - SISTEMA VETERINARIA PSP

## EJECUCIÓN PRINCIPAL

```bash
# Ejecutar el sistema principal
python main.py


# Ejecutar configuración inicial
python setup.py

# Ejecutar todas las pruebas unitarias
python -m tests.run_tests

# Ejecutar pruebas específicas
python -m tests.test_pacientes
python -m tests.test_usuarios
python -m tests.test_personal
python -m tests.test_citas
python -m tests.test_reportes

# Ejecutar pruebas con más detalles
python -m tests.test_pacientes -v  # Verbose mode

Usuario: admin
Contraseña: admin123
Nivel: Administrador

Usuario: recepcion
Contraseña: recepcion123  
Nivel: Recepción

Iniciar el sistema:

bash
python setup.py
python main.py


Hacer pruebas:

bash
python -m tests.run_tests
Generar reportes:


bash
# Los backups automáticos se guardan en backups/
ls -la backups/


# Inicio rápido
python main.py

# Probar todo  
python -m tests.run_tests

# Ver reportes
ls -la reportes/

# Ver backups
ls -la backups/