# models/personal_model.py
from models.database import get_db_connection

class PersonalMedico:
    def __init__(self, nombre, especialidad, telefono, activo=True, id=None):
        self.id = id
        self.nombre = nombre
        self.especialidad = especialidad
        self.telefono = telefono
        self.activo = activo
    
    def __str__(self):
        status = "Activo" if self.activo else "Inactivo"
        return f"{self.nombre} - {self.especialidad} ({status})"
    
    def guardar(self):
        """Guarda el personal médico en la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            if self.id:  # Actualización
                cursor.execute('''
                    UPDATE personal_medico 
                    SET nombre = ?, especialidad = ?, telefono = ?, activo = ?
                    WHERE id = ?
                ''', (self.nombre, self.especialidad, self.telefono, self.activo, self.id))
            else:  # Inserción
                cursor.execute('''
                    INSERT INTO personal_medico (nombre, especialidad, telefono, activo)
                    VALUES (?, ?, ?, ?)
                ''', (self.nombre, self.especialidad, self.telefono, self.activo))
            
            conn.commit()
            if not self.id:
                self.id = cursor.lastrowid
            
            print(f"✅ Personal médico '{self.nombre}' guardado exitosamente")
            return True
            
        except Exception as e:
            print(f"❌ Error al guardar personal médico: {e}")
            return False
        finally:
            conn.close()
    
    def desactivar(self):
        """Desactiva el personal médico"""
        self.activo = False
        return self.guardar()
    
    def activar(self):
        """Activa el personal médico"""
        self.activo = True
        return self.guardar()
    
    @staticmethod
    def obtener_todos(activos_only=True):
        """Obtiene todo el personal médico"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            if activos_only:
                cursor.execute('SELECT * FROM personal_medico WHERE activo = 1 ORDER BY nombre')
            else:
                cursor.execute('SELECT * FROM personal_medico ORDER BY nombre')
            
            personal_data = cursor.fetchall()
            
            personal_list = []
            for data in personal_data:
                personal = PersonalMedico(
                    id=data['id'],
                    nombre=data['nombre'],
                    especialidad=data['especialidad'],
                    telefono=data['telefono'],
                    activo=bool(data['activo'])
                )
                personal_list.append(personal)
            
            return personal_list
            
        except Exception as e:
            print(f"❌ Error al obtener personal médico: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_id(personal_id):
        """Busca personal médico por ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT * FROM personal_medico WHERE id = ?', (personal_id,))
            data = cursor.fetchone()
            
            if data:
                return PersonalMedico(
                    id=data['id'],
                    nombre=data['nombre'],
                    especialidad=data['especialidad'],
                    telefono=data['telefono'],
                    activo=bool(data['activo'])
                )
            return None
            
        except Exception as e:
            print(f"❌ Error al buscar personal médico: {e}")
            return None
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_especialidad(especialidad):
        """Busca personal médico por especialidad"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT * FROM personal_medico 
                WHERE especialidad LIKE ? AND activo = 1 
                ORDER BY nombre
            ''', (f'%{especialidad}%',))
            
            personal_data = cursor.fetchall()
            
            personal_list = []
            for data in personal_data:
                personal = PersonalMedico(
                    id=data['id'],
                    nombre=data['nombre'],
                    especialidad=data['especialidad'],
                    telefono=data['telefono'],
                    activo=bool(data['activo'])
                )
                personal_list.append(personal)
            
            return personal_list
            
        except Exception as e:
            print(f"❌ Error al buscar por especialidad: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def contar(activos_only=True):
        """Cuenta el personal médico"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            if activos_only:
                cursor.execute('SELECT COUNT(*) as total FROM personal_medico WHERE activo = 1')
            else:
                cursor.execute('SELECT COUNT(*) as total FROM personal_medico')
            
            resultado = cursor.fetchone()
            return resultado['total']
            
        except Exception as e:
            print(f"❌ Error al contar personal médico: {e}")
            return 0
        finally:
            conn.close()


    # models/personal_model.py (agregar estos métodos)
    @staticmethod
    def eliminar_personal(personal_id):
        """Elimina personal médico (solo si no tiene citas)"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # Verificar si tiene citas
            cursor.execute('SELECT COUNT(*) FROM citas WHERE personal_id = ?', (personal_id,))
            tiene_citas = cursor.fetchone()[0] > 0
            
            if tiene_citas:
                return False, "No se puede eliminar el personal porque tiene citas registradas"
            
            cursor.execute('DELETE FROM personal_medico WHERE id = ?', (personal_id,))
            conn.commit()
            
            if cursor.rowcount > 0:
                return True, "Personal médico eliminado exitosamente"
            else:
                return False, "No se encontró el personal médico"
                
        except Exception as e:
            return False, f"Error al eliminar personal: {e}"
        finally:
            conn.close()