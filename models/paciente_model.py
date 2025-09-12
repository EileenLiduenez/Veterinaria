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


    # models/paciente_model.py (agregar estos métodos)
    @staticmethod
    def actualizar_paciente(paciente_id, datos_actualizados):
        """Actualiza un paciente existente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                UPDATE pacientes 
                SET tipo_animal = ?, raza = ?, nombre_mascota = ?, sexo = ?,
                    peso = ?, alimentacion = ?, fecha_nacimiento = ?, nombre_propietario = ?
                WHERE id = ?
            ''', (
                datos_actualizados['tipo_animal'],
                datos_actualizados['raza'],
                datos_actualizados['nombre_mascota'],
                datos_actualizados['sexo'],
                datos_actualizados['peso'],
                datos_actualizados['alimentacion'],
                datos_actualizados['fecha_nacimiento'],
                datos_actualizados['nombre_propietario'],
                paciente_id
            ))
            
            conn.commit()
            return True, "Paciente actualizado exitosamente"
            
        except Exception as e:
            return False, f"Error al actualizar paciente: {e}"
        finally:
            conn.close()

    @staticmethod
    def eliminar_paciente(paciente_id):
        """Elimina un paciente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # Verificar si el paciente tiene citas
            cursor.execute('SELECT COUNT(*) FROM citas WHERE paciente_id = ?', (paciente_id,))
            tiene_citas = cursor.fetchone()[0] > 0
            
            if tiene_citas:
                return False, "No se puede eliminar el paciente porque tiene citas registradas"
            
            cursor.execute('DELETE FROM pacientes WHERE id = ?', (paciente_id,))
            conn.commit()
            
            if cursor.rowcount > 0:
                return True, "Paciente eliminado exitosamente"
            else:
                return False, "No se encontró el paciente"
                
        except Exception as e:
            return False, f"Error al eliminar paciente: {e}"
        finally:
            conn.close()