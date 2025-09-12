# models/cita_model.py
from models.database import get_db_connection
from datetime import datetime, timedelta

class Cita:
    def __init__(self, paciente_id, personal_id, usuario_id, fecha_hora, motivo, 
                 diagnostico=None, estado="programada", id=None):
        self.id = id
        self.paciente_id = paciente_id
        self.personal_id = personal_id
        self.usuario_id = usuario_id
        self.fecha_hora = fecha_hora
        self.motivo = motivo
        self.diagnostico = diagnostico
        self.estado = estado  # programada, completada, cancelada
    
    def __str__(self):
        return f"Cita {self.id} - {self.fecha_hora}: {self.motivo}"
    
    def guardar(self):
        """Guarda la cita en la base de datos"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            if self.id:  # Actualización
                cursor.execute('''
                    UPDATE citas 
                    SET paciente_id = ?, personal_id = ?, usuario_id = ?, 
                        fecha_hora = ?, motivo = ?, diagnostico = ?, estado = ?
                    WHERE id = ?
                ''', (self.paciente_id, self.personal_id, self.usuario_id, 
                      self.fecha_hora, self.motivo, self.diagnostico, 
                      self.estado, self.id))
            else:  # Inserción
                cursor.execute('''
                    INSERT INTO citas (paciente_id, personal_id, usuario_id, 
                                     fecha_hora, motivo, diagnostico, estado)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (self.paciente_id, self.personal_id, self.usuario_id, 
                      self.fecha_hora, self.motivo, self.diagnostico, 
                      self.estado))
            
            conn.commit()
            if not self.id:
                self.id = cursor.lastrowid
            
            print(f"✅ Cita guardada exitosamente (ID: {self.id})")
            return True
            
        except Exception as e:
            print(f"❌ Error al guardar cita: {e}")
            return False
        finally:
            conn.close()
    
    def completar(self, diagnostico):
        """Marca la cita como completada"""
        self.estado = "completada"
        self.diagnostico = diagnostico
        return self.guardar()
    
    def cancelar(self):
        """Cancela la cita"""
        self.estado = "cancelada"
        return self.guardar()
    
    @staticmethod
    def obtener_todas():
        """Obtiene todas las citas"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT c.*, p.nombre_mascota, per.nombre as nombre_personal
                FROM citas c
                LEFT JOIN pacientes p ON c.paciente_id = p.id
                LEFT JOIN personal_medico per ON c.personal_id = per.id
                ORDER BY c.fecha_hora DESC
            ''')
            citas_data = cursor.fetchall()
            
            citas = []
            for data in citas_data:
                cita = Cita(
                    id=data['id'],
                    paciente_id=data['paciente_id'],
                    personal_id=data['personal_id'],
                    usuario_id=data['usuario_id'],
                    fecha_hora=data['fecha_hora'],
                    motivo=data['motivo'],
                    diagnostico=data['diagnostico'],
                    estado=data['estado']
                )
                # Agregar información adicional para mostrar
                cita.nombre_mascota = data['nombre_mascota']
                cita.nombre_personal = data['nombre_personal']
                citas.append(cita)
            
            return citas
            
        except Exception as e:
            print(f"❌ Error al obtener citas: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_id(cita_id):
        """Busca cita por ID"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT c.*, p.nombre_mascota, per.nombre as nombre_personal
                FROM citas c
                LEFT JOIN pacientes p ON c.paciente_id = p.id
                LEFT JOIN personal_medico per ON c.personal_id = per.id
                WHERE c.id = ?
            ''', (cita_id,))
            
            data = cursor.fetchone()
            
            if data:
                cita = Cita(
                    id=data['id'],
                    paciente_id=data['paciente_id'],
                    personal_id=data['personal_id'],
                    usuario_id=data['usuario_id'],
                    fecha_hora=data['fecha_hora'],
                    motivo=data['motivo'],
                    diagnostico=data['diagnostico'],
                    estado=data['estado']
                )
                cita.nombre_mascota = data['nombre_mascota']
                cita.nombre_personal = data['nombre_personal']
                return cita
            return None
            
        except Exception as e:
            print(f"❌ Error al buscar cita: {e}")
            return None
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_fecha(fecha):
        """Busca citas por fecha"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT c.*, p.nombre_mascota, per.nombre as nombre_personal
                FROM citas c
                LEFT JOIN pacientes p ON c.paciente_id = p.id
                LEFT JOIN personal_medico per ON c.personal_id = per.id
                WHERE DATE(c.fecha_hora) = ?
                ORDER BY c.fecha_hora
            ''', (fecha,))
            
            citas_data = cursor.fetchall()
            
            citas = []
            for data in citas_data:
                cita = Cita(
                    id=data['id'],
                    paciente_id=data['paciente_id'],
                    personal_id=data['personal_id'],
                    usuario_id=data['usuario_id'],
                    fecha_hora=data['fecha_hora'],
                    motivo=data['motivo'],
                    diagnostico=data['diagnostico'],
                    estado=data['estado']
                )
                cita.nombre_mascota = data['nombre_mascota']
                cita.nombre_personal = data['nombre_personal']
                citas.append(cita)
            
            return citas
            
        except Exception as e:
            print(f"❌ Error al buscar citas por fecha: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def buscar_por_paciente(paciente_id):
        """Busca citas por paciente"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT c.*, p.nombre_mascota, per.nombre as nombre_personal
                FROM citas c
                LEFT JOIN pacientes p ON c.paciente_id = p.id
                LEFT JOIN personal_medico per ON c.personal_id = per.id
                WHERE c.paciente_id = ?
                ORDER BY c.fecha_hora DESC
            ''', (paciente_id,))
            
            citas_data = cursor.fetchall()
            
            citas = []
            for data in citas_data:
                cita = Cita(
                    id=data['id'],
                    paciente_id=data['paciente_id'],
                    personal_id=data['personal_id'],
                    usuario_id=data['usuario_id'],
                    fecha_hora=data['fecha_hora'],
                    motivo=data['motivo'],
                    diagnostico=data['diagnostico'],
                    estado=data['estado']
                )
                cita.nombre_mascota = data['nombre_mascota']
                cita.nombre_personal = data['nombre_personal']
                citas.append(cita)
            
            return citas
            
        except Exception as e:
            print(f"❌ Error al buscar citas por paciente: {e}")
            return []
        finally:
            conn.close()
    
    @staticmethod
    def verificar_disponibilidad(personal_id, fecha_hora):
        """Verifica si el personal está disponible en esa fecha/hora"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            # Verificar citas en un rango de 1 hora alrededor
            fecha_inicio = (datetime.strptime(fecha_hora, '%Y-%m-%d %H:%M') - timedelta(minutes=30)).strftime('%Y-%m-%d %H:%M')
            fecha_fin = (datetime.strptime(fecha_hora, '%Y-%m-%d %H:%M') + timedelta(minutes=30)).strftime('%Y-%m-%d %H:%M')
            
            cursor.execute('''
                SELECT COUNT(*) as total 
                FROM citas 
                WHERE personal_id = ? 
                AND estado != 'cancelada'
                AND fecha_hora BETWEEN ? AND ?
            ''', (personal_id, fecha_inicio, fecha_fin))
            
            resultado = cursor.fetchone()
            return resultado['total'] == 0
            
        except Exception as e:
            print(f"❌ Error al verificar disponibilidad: {e}")
            return False
        finally:
            conn.close()
    
    @staticmethod
    def contar_por_estado(estado=None):
        """Cuenta citas por estado"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            if estado:
                cursor.execute('SELECT COUNT(*) as total FROM citas WHERE estado = ?', (estado,))
            else:
                cursor.execute('SELECT COUNT(*) as total FROM citas')
            
            resultado = cursor.fetchone()
            return resultado['total']
            
        except Exception as e:
            print(f"❌ Error al contar citas: {e}")
            return 0
        finally:
            conn.close()