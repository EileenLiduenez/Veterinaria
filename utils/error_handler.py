# utils/error_handler.py
import logging
from datetime import datetime
import os
import traceback

class ErrorHandler:
    _instance = None
    
    def __init__(self):
        self.setup_logging()
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = ErrorHandler()
        return cls._instance
    
    def setup_logging(self):
        """Configura el sistema de logging para errores"""
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        log_file = f"logs/errores_{datetime.now().strftime('%Y%m%d')}.log"
        
        logging.basicConfig(
            level=logging.ERROR,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger('error_logger')
    
    def log_error(self, error_type, error_message, module_name=""):
        """Registra un error en el sistema de logging"""
        error_msg = f"{module_name} - {error_type}: {error_message}"
        self.logger.error(error_msg)
        
        # También guardar en archivo adicional para PSP
        self._save_psp_error_log(error_type, error_message, module_name)
    
    def _save_psp_error_log(self, error_type, error_message, module_name):
        """Guarda errores específicos para el reporte PSP"""
        psp_error_log = "psp_error_log.txt"
        with open(psp_error_log, 'a', encoding='utf-8') as f:
            f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | ")
            f.write(f"{module_name} | {error_type} | {error_message}\n")
    
    def handle_exception(self, exception, module_name=""):
        """Maneja excepciones y las registra"""
        error_type = type(exception).__name__
        error_message = str(exception)
        
        self.log_error(error_type, error_message, module_name)
        
        # Mostrar mensaje amigable al usuario
        return f"❌ Error en {module_name}: {error_message}"
    
    def get_error_stats(self):
        """Obtiene estadísticas de errores para PSP"""
        try:
            if os.path.exists('psp_error_log.txt'):
                with open('psp_error_log.txt', 'r', encoding='utf-8') as f:
                    errors = f.readlines()
                return len(errors)
            return 0
        except:
            return 0

# Instancia global
error_handler = ErrorHandler.get_instance()