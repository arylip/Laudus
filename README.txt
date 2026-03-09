# Laudus API Sync Project

## Descripción
Este proyecto sincroniza datos contables (Balance y Libro Mayor) desde la API de Laudus ERP hacia una base de datos PostgreSQL alojada en Supabase. Utiliza un script en Python que se ejecuta para obtener la última fecha sincronizada, consultar los datos correspondientes al siguiente rango de fechas e insertarlos en las tablas de Supabase.

## Estructura del Proyecto
- `sync.py`: Script principal de ejecución. Mantiene la lógica central de sincronización.
- `utils/dates.py`: Módulo utilitario para el cálculo de rangos de fechas (inicio y fin del próximo mes a consultar).
- `config/laudus_config.py`: Configuración de credenciales y generación de las URLs y parámetros (endpoints) para Laudus.
- `config/supabase_config.py`: Configuración e inicialización del cliente de base de datos Supabase usando PostgREST.
- `services/laudus_service.py`: Servicio base para manejar la autenticación, tokens y peticiones HTTP GET genéricas hacia la API.
- `services/balance_sheet_service.py` & `services/ledger_service.py`: Wrappers diseñados para consumir dominios específicos.

## Requisitos
1. Python 3.9+
2. Instalar los paquetes correspondientes (p.ej.: `requests`, `python-dotenv`, `postgrest-py`, etc).
3. Asegurarse de tener configurado un archivo `.env` en la raíz del proyecto con el siguiente contenido:
   - LAUDUS_USERNAME
   - LAUDUS_PASSWORD
   - LAUDUS_COMPANYVATID
   - SUPABASE_URL
   - SUPABASE_API_KEY

## Ejecución
Ejecute el pipeline principal mediante:
python sync.py

Si el script intenta consultar registros para fechas en el futuro de manera anticipada, se detendrá previniendo comportamientos indeseados y mostrará un "error de fecha".
