# views/reporte_view.py
from datetime import datetime
import os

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
        
    @staticmethod
    def exportar_a_texto(datos, nombre_archivo, tipo_reporte):
        """Exporta el reporte a un archivo de texto en la carpeta reportes/"""
        try:
            # Asegurar que la carpeta reportes existe
            if not os.path.exists('reportes'):
                os.makedirs('reportes')
            
            # Crear la ruta completa dentro de la carpeta reportes
            ruta_completa = os.path.join('reportes', nombre_archivo)
            
            with open(ruta_completa, 'w', encoding='utf-8') as f:
                # Escribir encabezado
                f.write(f"🏥 REPORTE VETERINARIA - {tipo_reporte.upper()}\n")
                f.write("=" * 60 + "\n")
                f.write(f"📅 Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 60 + "\n\n")
                
                # Contenido específico para cada tipo de reporte
                if tipo_reporte == 'pacientes':
                    ReporteView._exportar_pacientes(f, datos)
                elif tipo_reporte == 'citas':
                    ReporteView._exportar_citas(f, datos)
                elif tipo_reporte == 'personal':
                    ReporteView._exportar_personal(f, datos)
                elif tipo_reporte == 'estadisticas':
                    ReporteView._exportar_estadisticas(f, datos)
                elif tipo_reporte == 'completo':
                    ReporteView._exportar_completo(f, datos)
                    
            return True, f"Reporte exportado como {ruta_completa}"
        except Exception as e:
            return False, f"Error al exportar reporte: {e}"

    # Métodos auxiliares para cada tipo de exportación
    @staticmethod
    def _exportar_pacientes(f, datos):
        """Exportar reporte de pacientes"""
        f.write(f"📊 TOTAL PACIENTES: {datos['total_pacientes']}\n\n")
        
        f.write("🐾 DISTRIBUCIÓN POR TIPO DE ANIMAL:\n")
        f.write("-" * 40 + "\n")
        for tipo, cantidad in datos['por_tipo_animal'].items():
            f.write(f"  {tipo.capitalize():<15}: {cantidad:>3}\n")
        
        f.write(f"\n📋 LISTA DE PACIENTES ({len(datos['pacientes'])}):\n")
        f.write("=" * 70 + "\n")
        for i, paciente in enumerate(datos['pacientes'], 1):
            f.write(f"{i:2d}. {paciente.nombre_mascota} ({paciente.tipo_animal} - {paciente.raza})\n")
            f.write(f"    Dueño: {paciente.nombre_propietario}\n")
            f.write(f"    Peso: {paciente.peso} kg | Sexo: {paciente.sexo}\n")
            f.write(f"    Nacimiento: {paciente.fecha_nacimiento}\n")
            f.write(f"    Alimentación: {paciente.alimentacion}\n")
            f.write("-" * 70 + "\n")

    @staticmethod
    def _exportar_citas(f, datos):
        """Exportar reporte de citas"""
        f.write(f"📅 TOTAL CITAS: {datos['total_citas']}\n")
        f.write(f"✅ Completadas: {datos['completadas']}\n")
        f.write(f"⏰ Programadas: {datos['programadas']}\n")
        f.write(f"❌ Canceladas: {datos['canceladas']}\n\n")
        
        if datos['citas_por_mes']:
            f.write("📆 CITAS POR MES:\n")
            f.write("-" * 25 + "\n")
            for mes, cantidad in datos['citas_por_mes'].items():
                f.write(f"  {mes}: {cantidad} citas\n")
            f.write("\n")
        
        f.write(f"📋 ÚLTIMAS CITAS ({len(datos['citas'])}):\n")
        f.write("=" * 80 + "\n")
        for i, cita in enumerate(datos['citas'][:10], 1):
            estado_icon = "✅" if cita.estado == "completada" else "⏰" if cita.estado == "programada" else "❌"
            f.write(f"{i:2d}. {estado_icon} {getattr(cita, 'fecha_hora', 'N/A')}\n")
            f.write(f"    🐾 {getattr(cita, 'nombre_mascota', 'N/A')}\n")
            f.write(f"    👨‍⚕️ {getattr(cita, 'nombre_personal', 'N/A')}\n")
            f.write(f"    📝 {getattr(cita, 'motivo', 'N/A')}\n")
            f.write(f"    🏥 Estado: {getattr(cita, 'estado', 'N/A')}\n")
            if getattr(cita, 'diagnostico', None):
                f.write(f"    💊 Diagnóstico: {cita.diagnostico}\n")
            f.write("-" * 80 + "\n")

    @staticmethod
    def _exportar_personal(f, datos):
        """Exportar reporte de personal"""
        f.write(f"👨‍⚕️ TOTAL PERSONAL: {datos['total_personal']}\n")
        f.write(f"✅ Activos: {datos['activos']}\n")
        f.write(f"❌ Inactivos: {datos['inactivos']}\n\n")
        
        if datos['por_especialidad']:
            f.write("📊 DISTRIBUCIÓN POR ESPECIALIDAD:\n")
            f.write("-" * 35 + "\n")
            for especialidad, cantidad in datos['por_especialidad'].items():
                f.write(f"  {especialidad:<20}: {cantidad:>2}\n")
            f.write("\n")
        
        f.write(f"📋 LISTA DE PERSONAL ({len(datos['personal'])}):\n")
        f.write("=" * 60 + "\n")
        for i, personal in enumerate(datos['personal'], 1):
            status = "✅ Activo" if personal.activo else "❌ Inactivo"
            f.write(f"{i:2d}. {personal.nombre}\n")
            f.write(f"    Especialidad: {personal.especialidad}\n")
            f.write(f"    Teléfono: {personal.telefono}\n")
            f.write(f"    Estado: {status}\n")
            f.write("-" * 60 + "\n")

    @staticmethod
    def _exportar_estadisticas(f, datos):
        """Exportar reporte de estadísticas"""
        f.write("📈 ESTADÍSTICAS GENERALES DEL SISTEMA\n")
        f.write("=" * 50 + "\n\n")
        
        f.write("📊 DATOS GENERALES:\n")
        f.write("-" * 25 + "\n")
        f.write(f"👥  Pacientes: {datos['total_pacientes']:>6}\n")
        f.write(f"📅  Citas: {datos['total_citas']:>10}\n")
        f.write(f"👨‍⚕️  Personal médico: {datos['total_personal']:>3}\n")
        f.write(f"👤  Usuarios: {datos['total_usuarios']:>8}\n")
        f.write(f"📆  Citas este mes: {datos['citas_mes_actual']:>4}\n\n")
        
        f.write("🎯 RESUMEN DEL SISTEMA:\n")
        f.write("-" * 25 + "\n")
        if datos['total_pacientes'] == 0:
            f.write("⚠️  No hay pacientes registrados\n")
        else:
            f.write(f"🐕‍🦺 {datos['total_pacientes']} pacientes en el sistema\n")
        
        if datos['total_citas'] == 0:
            f.write("⚠️  No hay citas programadas\n")
        else:
            f.write(f"📅 {datos['total_citas']} citas en total\n")
        
        if datos['total_personal'] == 0:
            f.write("⚠️  No hay personal médico registrado\n")
        else:
            f.write(f"👨‍⚕️ {datos['total_personal']} miembros del personal médico\n")

    @staticmethod
    def _exportar_completo(f, datos):
        """Exportar reporte completo"""
        f.write("📘 REPORTE COMPLETO DEL SISTEMA\n")
        f.write("=" * 60 + "\n\n")
        
        ReporteView._exportar_estadisticas(f, datos['estadisticas'])
        f.write("\n" + "=" * 60 + "\n\n")
        ReporteView._exportar_pacientes(f, datos['pacientes'])
        f.write("\n" + "=" * 60 + "\n\n")
        ReporteView._exportar_citas(f, datos['citas'])
        f.write("\n" + "=" * 60 + "\n\n")
        ReporteView._exportar_personal(f, datos['personal'])