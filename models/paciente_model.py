# models/paciente_model.py
from models.database import get_db_connection

class Paciente:
    def __init__(self, tipo_animal, raza, nombre_mascota, sexo, peso, alimentacion, 
                 fecha_nacimiento, nombre_propietario, id=None):
        self.id = id
        self.tipo_animal = tipo_animal
        self.raza = raza
        self.nombre_mascota = nombre_mascota
        self.sexo = sexo
        self.peso = peso
        self.alimentacion = alimentacion
        self.fecha_nacimiento = fecha_nacimiento
        self.nombre_propietario = nombre_propietario
    
    def __str__(self):
        return f"Paciente {self.id}: {self.nombre_mascota} ({self.tipo_animal}) - Dueño: {self.nombre_propietario}"
    
    def guardar(self):
        """Guarda el paciente en la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO pacientes (tipo_animal, raza, nombre_mascota, sexo, peso, 
                                     alimentacion, fecha_nacimiento, nombre_propietario)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (self.tipo_animal, self.raza, self.nombre_mascota, self.sexo, self.peso,
                 self.alimentacion, self.fecha_nacimiento, self.nombre_propietario))
            
            conn.commit()
            self.id = cursor.lastrowid  # Obtenemos el ID que se generó
            print(f"✅ Paciente '{self.nombre_mascota}' guardado exitosamente (ID: {self.id})")
            return True
            
        except Exception as e:
            print(f"❌ Error al guardar paciente: {e}")
            return False
            
        finally:
            conn.close()
    
    @staticmethod
    def obtener_todos():
        """Obtiene todos los pacientes de la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM pacientes ORDER BY id')
            pacientes_data = cursor.fetchall()
            
            pacientes = []
            for data in pacientes_data:
                paciente = Paciente(
                    id=data['id'],
                    tipo_animal=data['tipo_animal'],
                    raza=data['raza'],
                    nombre_mascota=data['nombre_mascota'],
                    sexo=data['sexo'],
                    peso=data['peso'],
                    alimentacion=data['alimentacion'],
                    fecha_nacimiento=data['fecha_nacimiento'],
                    nombre_propietario=data['nombre_propietario']
                )
                pacientes.append(paciente)
            
            return pacientes
            
        except Exception as e:
            print(f"❌ Error al obtener pacientes: {e}")
            return []
            
        finally:
            conn.close()
    
    @staticmethod
    def contar():
        """Cuenta cuántos pacientes hay en la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT COUNT(*) as total FROM pacientes')
            resultado = cursor.fetchone()
            return resultado['total']
            
        except Exception as e:
            print(f"❌ Error al contar pacientes: {e}")
            return 0
            
        finally:
            conn.close()