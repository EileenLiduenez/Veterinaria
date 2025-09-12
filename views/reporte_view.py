# views/reporte_view.py
from datetime import datetime

class ReporteView:
    @staticmethod
    def mostrar_menu():
        """Muestra el menú de reportes"""
        print("\n📊 MÓDULO DE REPORTES")
        print("=" * 25)
        print("1. Reporte de Pacientes")
        print("2. Reporte de Citas")
        print("3. Reporte de Personal Médico")
        print("4. Reporte de Estadísticas Generales")
        print("5. Reporte Completo")
        print("6. Volver al menú principal")
        print("=" * 25)
    
    @staticmethod
    def obtener_opcion():
        """Obtiene la opción del usuario"""
        try:
            opcion = input("\nSelecciona una opción (1-6): ").strip()
            return int(opcion)
        except ValueError:
            return -1
        

    @staticmethod
    def confirmar_accion(mensaje):
        """Solicita confirmación para una acción"""
        respuesta = input(f"\n{mensaje} (s/n): ").strip().lower()
        return respuesta in ['s', 'si', 'sí', 'yes', 'y']
    
    @staticmethod
    def mostrar_reporte_pacientes(datos):
        """Muestra reporte de pacientes"""
        print("\n📊 REPORTE DE PACIENTES")
        print("=" * 50)
        print(f"Total de pacientes: {datos['total_pacientes']}")
        print("\n📈 Distribución por tipo de animal:")
        print("-" * 30)
        
        for tipo, cantidad in datos['por_tipo_animal'].items():
            print(f"  {tipo.capitalize()}: {cantidad}")
        
        print(f"\n📋 Lista de pacientes ({len(datos['pacientes'])}):")
        print("=" * 60)
        
        for i, paciente in enumerate(datos['pacientes'], 1):
            print(f"{i}. {paciente.nombre_mascota} ({paciente.tipo_animal})")
            print(f"   Dueño: {paciente.nombre_propietario}")
            print(f"   Raza: {paciente.raza} | Peso: {paciente.peso} kg")
            print("-" * 60)
    
    @staticmethod
    def mostrar_reporte_citas(datos):
        """Muestra reporte de citas"""
        print("\n📅 REPORTE DE CITAS")
        print("=" * 50)
        print(f"Total de citas: {datos['total_citas']}")
        print(f"📈 Programadas: {datos['programadas']}")
        print(f"✅ Completadas: {datos['completadas']}")
        print(f"❌ Canceladas: {datos['canceladas']}")
        
        if datos['citas_por_mes']:
            print(f"\n📆 Citas por mes:")
            print("-" * 20)
            for mes, cantidad in datos['citas_por_mes'].items():
                print(f"  {mes}: {cantidad} citas")
        
        print(f"\n📋 Últimas citas ({len(datos['citas'])}):")
        print("=" * 70)
        
        for i, cita in enumerate(datos['citas'][:10], 1):  # Mostrar solo las 10 más recientes
            estado_icon = "✅" if cita.estado == "completada" else "⏰" if cita.estado == "programada" else "❌"
            print(f"{i}. {estado_icon} {getattr(cita, 'fecha_hora', 'N/A')}")
            print(f"   🐾 {getattr(cita, 'nombre_mascota', 'N/A')}")
            print(f"   👨‍⚕️ {getattr(cita, 'nombre_personal', 'N/A')}")
            print(f"   📝 {getattr(cita, 'motivo', 'N/A')}")
            print(f"   🏥 Estado: {getattr(cita, 'estado', 'N/A')}")
            print("-" * 70)
    
    @staticmethod
    def mostrar_reporte_personal(datos):
        """Muestra reporte de personal médico"""
        print("\n👨‍⚕️ REPORTE DE PERSONAL MÉDICO")
        print("=" * 50)
        print(f"Total de personal: {datos['total_personal']}")
        print(f"✅ Activos: {datos['activos']}")
        print(f"❌ Inactivos: {datos['inactivos']}")
        
        if datos['por_especialidad']:
            print(f"\n📊 Distribución por especialidad:")
            print("-" * 30)
            for especialidad, cantidad in datos['por_especialidad'].items():
                print(f"  {especialidad}: {cantidad}")
        
        print(f"\n📋 Lista de personal ({len(datos['personal'])}):")
        print("=" * 60)
        
        for i, personal in enumerate(datos['personal'], 1):
            status = "✅ Activo" if personal.activo else "❌ Inactivo"
            print(f"{i}. {personal.nombre}")
            print(f"   Especialidad: {personal.especialidad}")
            print(f"   Teléfono: {personal.telefono}")
            print(f"   Estado: {status}")
            print("-" * 60)
    
    @staticmethod
    def mostrar_reporte_estadisticas(datos):
        """Muestra reporte de estadísticas generales"""
        print("\n📈 REPORTE DE ESTADÍSTICAS GENERALES")
        print("=" * 50)
        print(f"🏥 SISTEMA VETERINARIA - ESTADÍSTICAS")
        print("=" * 50)
        print(f"📅 Fecha de generación: {datos['fecha_generacion']}")
        print("\n📊 DATOS GENERALES:")
        print("-" * 30)
        print(f"👥 Total pacientes: {datos['total_pacientes']}")
        print(f"📅 Total citas: {datos['total_citas']}")
        print(f"👨‍⚕️ Total personal médico: {datos['total_personal']}")
        print(f"👤 Total usuarios: {datos['total_usuarios']}")
        print(f"📆 Citas este mes: {datos['citas_mes_actual']}")
        
        # Calcular porcentajes si hay datos
        if datos['total_citas'] > 0:
            porcentaje_completadas = (datos.get('completadas', 0) / datos['total_citas']) * 100
            print(f"✅ Porcentaje de citas completadas: {porcentaje_completadas:.1f}%")
        
        print("\n🎯 RESUMEN DEL SISTEMA:")
        print("-" * 25)
        if datos['total_pacientes'] == 0:
            print("⚠️  No hay pacientes registrados")
        else:
            print(f"🐕‍🦺 {datos['total_pacientes']} pacientes en el sistema")
        
        if datos['total_citas'] == 0:
            print("⚠️  No hay citas programadas")
        else:
            print(f"📅 {datos['total_citas']} citas en total")
        
        if datos['total_personal'] == 0:
            print("⚠️  No hay personal médico registrado")
        else:
            print(f"👨‍⚕️ {datos['total_personal']} miembros del personal médico")
    
    @staticmethod
    def mostrar_reporte_completo(datos):
        """Muestra reporte completo"""
        print("\n📘 REPORTE COMPLETO DEL SISTEMA")
        print("=" * 60)
        print(f"🏥 VETERINARIA - REPORTE COMPLETO")
        print(f"📅 Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        
        # Mostrar cada sección
        ReporteView.mostrar_reporte_estadisticas(datos['estadisticas'])
        print("\n" + "=" * 60)
        ReporteView.mostrar_reporte_pacientes(datos['pacientes'])
        print("\n" + "=" * 60)
        ReporteView.mostrar_reporte_citas(datos['citas'])
        print("\n" + "=" * 60)
        ReporteView.mostrar_reporte_personal(datos['personal'])
    
    @staticmethod
    def mostrar_mensaje(mensaje, tipo="info"):
        """Muestra mensajes al usuario"""
        iconos = {"error": "❌", "success": "✅", "info": "ℹ️ ", "warning": "⚠️ "}
        print(f"{iconos.get(tipo, 'ℹ️ ')} {mensaje}")


    @staticmethod
    def confirmar_accion(mensaje):
        """Solicita confirmación para una acción"""
        respuesta = input(f"\n{mensaje} (s/n): ").strip().lower()
        return respuesta in ['s', 'si', 'sí', 'yes', 'y']
    
    # views/reporte_view.py (reemplazar el método completo)
    @staticmethod
    def exportar_a_texto(datos, nombre_archivo, tipo_reporte):
        """Exporta el reporte a un archivo de texto - VERSIÓN CORREGIDA"""
        try:
            with open(nombre_archivo, 'w', encoding='utf-8') as f:
                # Escribir directamente en el archivo
                if tipo_reporte == 'completo':
                    contenido = ReporteView._generar_contenido_completo(datos)
                elif tipo_reporte == 'pacientes':
                    contenido = ReporteView._generar_contenido_pacientes(datos)
                elif tipo_reporte == 'citas':
                    contenido = ReporteView._generar_contenido_citas(datos)
                elif tipo_reporte == 'personal':
                    contenido = ReporteView._generar_contenido_personal(datos)
                elif tipo_reporte == 'estadisticas':
                    contenido = ReporteView._generar_contenido_estadisticas(datos)
                
                f.write(contenido)
            
            return True, f"Reporte exportado como {nombre_archivo}"
        except Exception as e:
            return False, f"Error al exportar reporte: {e}"
    
    # Métodos auxiliares para generar contenido
    @staticmethod
    def _generar_contenido_completo(datos):
        """Genera contenido para reporte completo"""
        contenido = "📘 REPORTE COMPLETO DEL SISTEMA\n"
        contenido += "=" * 60 + "\n"
        contenido += f"🏥 VETERINARIA - REPORTE COMPLETO\n"
        contenido += f"📅 Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        contenido += "=" * 60 + "\n\n"
        
        contenido += ReporteView._generar_contenido_estadisticas(datos['estadisticas'])
        contenido += "\n" + "=" * 60 + "\n\n"
        contenido += ReporteView._generar_contenido_pacientes(datos['pacientes'])
        contenido += "\n" + "=" * 60 + "\n\n"
        contenido += ReporteView._generar_contenido_citas(datos['citas'])
        contenido += "\n" + "=" * 60 + "\n\n"
        contenido += ReporteView._generar_contenido_personal(datos['personal'])
        
        return contenido
    
    @staticmethod
    def _generar_contenido_pacientes(datos):
        """Genera contenido para reporte de pacientes"""
        contenido = "📊 REPORTE DE PACIENTES\n"
        contenido += "=" * 50 + "\n"
        contenido += f"Total de pacientes: {datos['total_pacientes']}\n"
        contenido += "\n📈 Distribución por tipo de animal:\n"
        contenido += "-" * 30 + "\n"
        
        for tipo, cantidad in datos['por_tipo_animal'].items():
            contenido += f"  {tipo.capitalize()}: {cantidad}\n"
        
        contenido += f"\n📋 Lista de pacientes ({len(datos['pacientes'])}):\n"
        contenido += "=" * 60 + "\n"
        
        for i, paciente in enumerate(datos['pacientes'], 1):
            contenido += f"{i}. {paciente.nombre_mascota} ({paciente.tipo_animal})\n"
            contenido += f"   Dueño: {paciente.nombre_propietario}\n"
            contenido += f"   Raza: {paciente.raza} | Peso: {paciente.peso} kg\n"
            contenido += "-" * 60 + "\n"
        
        return contenido
    
    @staticmethod
    def _generar_contenido_citas(datos):
        """Genera contenido para reporte de citas"""
        contenido = "📅 REPORTE DE CITAS\n"
        contenido += "=" * 50 + "\n"
        contenido += f"Total de citas: {datos['total_citas']}\n"
        contenido += f"📈 Programadas: {datos['programadas']}\n"
        contenido += f"✅ Completadas: {datos['completadas']}\n"
        contenido += f"❌ Canceladas: {datos['canceladas']}\n"
        
        if datos['citas_por_mes']:
            contenido += f"\n📆 Citas por mes:\n"
            contenido += "-" * 20 + "\n"
            for mes, cantidad in datos['citas_por_mes'].items():
                contenido += f"  {mes}: {cantidad} citas\n"
        
        contenido += f"\n📋 Últimas citas ({min(10, len(datos['citas']))} de {len(datos['citas'])}):\n"
        contenido += "=" * 70 + "\n"
        
        for i, cita in enumerate(datos['citas'][:10], 1):
            estado_icon = "✅" if cita.estado == "completada" else "⏰" if cita.estado == "programada" else "❌"
            contenido += f"{i}. {estado_icon} {getattr(cita, 'fecha_hora', 'N/A')}\n"
            contenido += f"   🐾 {getattr(cita, 'nombre_mascota', 'N/A')}\n"
            contenido += f"   👨‍⚕️ {getattr(cita, 'nombre_personal', 'N/A')}\n"
            contenido += f"   📝 {getattr(cita, 'motivo', 'N/A')}\n"
            contenido += f"   🏥 Estado: {getattr(cita, 'estado', 'N/A')}\n"
            contenido += "-" * 70 + "\n"
        
        return contenido
    
    @staticmethod
    def _generar_contenido_personal(datos):
        """Genera contenido para reporte de personal"""
        contenido = "👨‍⚕️ REPORTE DE PERSONAL MÉDICO\n"
        contenido += "=" * 50 + "\n"
        contenido += f"Total de personal: {datos['total_personal']}\n"
        contenido += f"✅ Activos: {datos['activos']}\n"
        contenido += f"❌ Inactivos: {datos['inactivos']}\n"
        
        if datos['por_especialidad']:
            contenido += f"\n📊 Distribución por especialidad:\n"
            contenido += "-" * 30 + "\n"
            for especialidad, cantidad in datos['por_especialidad'].items():
                contenido += f"  {especialidad}: {cantidad}\n"
        
        contenido += f"\n📋 Lista de personal ({len(datos['personal'])}):\n"
        contenido += "=" * 60 + "\n"
        
        for i, personal in enumerate(datos['personal'], 1):
            status = "✅ Activo" if personal.activo else "❌ Inactivo"
            contenido += f"{i}. {personal.nombre}\n"
            contenido += f"   Especialidad: {personal.especialidad}\n"
            contenido += f"   Teléfono: {personal.telefono}\n"
            contenido += f"   Estado: {status}\n"
            contenido += "-" * 60 + "\n"
        
        return contenido
    
    @staticmethod
    def _generar_contenido_estadisticas(datos):
        """Genera contenido para reporte de estadísticas"""
        contenido = "📈 REPORTE DE ESTADÍSTICAS GENERALES\n"
        contenido += "=" * 50 + "\n"
        contenido += f"🏥 SISTEMA VETERINARIA - ESTADÍSTICAS\n"
        contenido += "=" * 50 + "\n"
        contenido += f"📅 Fecha de generación: {datos['fecha_generacion']}\n"
        contenido += "\n📊 DATOS GENERALES:\n"
        contenido += "-" * 30 + "\n"
        contenido += f"👥 Total pacientes: {datos['total_pacientes']}\n"
        contenido += f"📅 Total citas: {datos['total_citas']}\n"
        contenido += f"👨‍⚕️ Total personal médico: {datos['total_personal']}\n"
        contenido += f"👤 Total usuarios: {datos['total_usuarios']}\n"
        contenido += f"📆 Citas este mes: {datos['citas_mes_actual']}\n"
        
        # Calcular porcentajes si hay datos
        if datos['total_citas'] > 0:
            porcentaje_completadas = (datos.get('completadas', 0) / datos['total_citas']) * 100
            contenido += f"✅ Porcentaje de citas completadas: {porcentaje_completadas:.1f}%\n"
        
        contenido += "\n🎯 RESUMEN DEL SISTEMA:\n"
        contenido += "-" * 25 + "\n"
        if datos['total_pacientes'] == 0:
            contenido += "⚠️  No hay pacientes registrados\n"
        else:
            contenido += f"🐕‍🦺 {datos['total_pacientes']} pacientes en el sistema\n"
        
        if datos['total_citas'] == 0:
            contenido += "⚠️  No hay citas programadas\n"
        else:
            contenido += f"📅 {datos['total_citas']} citas en total\n"
        
        if datos['total_personal'] == 0:
            contenido += "⚠️  No hay personal médico registrado\n"
        else:
            contenido += f"👨‍⚕️ {datos['total_personal']} miembros del personal médico\n"
        
        return contenido