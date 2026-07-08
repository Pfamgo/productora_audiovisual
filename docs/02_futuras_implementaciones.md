# Próximos Pasos y Futuras Implementaciones

Para escalar el proyecto de la productora audiovisual, se proponen las siguientes mejoras técnicas:

1. **Persistencia de Base de Datos**:
   - Migrar de SQLite a PostgreSQL si el volumen de solicitudes de cotización aumenta considerablemente. En Render esto requerirá un disco persistente o usar una instancia administrada.
2. **Pasarela de Pago o Cotizador en Tiempo Real**:
   - Añadir lógica de JavaScript en las plantillas para calcular un presupuesto estimado según los días de arriendo de equipos seleccionados.
3. **Manejo de Archivos Multimedia (S3 / Cloudinary)**:
   - Añadir campos de imagen (`ImageField`) al modelo `Servicio` para renderizar fotos reales de los racks de audio, cámaras CCTV e interfaces de streaming, usando almacenamiento externo compatible con Render.
