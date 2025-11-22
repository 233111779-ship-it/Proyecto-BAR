#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Generador de PDF con documentación del Sistema Bar POS
Este script crea un PDF con toda la documentación del código HTML del sistema
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from datetime import datetime
import os

# Configuración
PDF_NAME = "Bar_POS_Documentacion.pdf"
FRONTEND_PATH = "C:\\xampp\\htdocs\\frontend"

# Crear documento PDF
doc = SimpleDocTemplate(PDF_NAME, pagesize=letter,
                        rightMargin=72, leftMargin=72,
                        topMargin=72, bottomMargin=18)

# Lista para almacenar elementos del PDF
elements = []

# Estilos
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#4F46E5'),
    spaceAfter=30,
    alignment=1
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#1F2937'),
    spaceAfter=12,
    spaceBefore=12
)

# Título principal
elements.append(Paragraph("Sistema Bar POS", title_style))
elements.append(Paragraph("Documentación Completa del Frontend", styles['Heading2']))
elements.append(Spacer(1, 0.3*inch))

# Información general
info_text = f"""
<b>Fecha de Generación:</b> {datetime.now().strftime('%d de %B de %Y a las %H:%M')}<br/>
<b>Versión:</b> 1.0<br/>
<b>Tecnologías:</b> HTML5, Tailwind CSS, Alpine.js<br/>
<b>Descripción:</b> Documentación completa de todas las páginas HTML del sistema POS para la gestión 
de un bar, incluyendo login, dashboard, gestión de pedidos, productos, cocteles, empleados y reportes.
"""
elements.append(Paragraph(info_text, styles['Normal']))
elements.append(Spacer(1, 0.5*inch))

# Tabla de contenidos
elements.append(Paragraph("Tabla de Contenidos", heading_style))
contenidos = [
    "1. Introducción General",
    "2. login.html - Página de Autenticación",
    "3. base.html - Plantilla Base",
    "4. dashboard.html - Panel Principal",
    "5. pedidos.html - Gestión de Pedidos",
    "6. productos.html - Inventario de Productos",
    "7. cocteles.html - Gestión de Cocteles",
    "8. empleados.html - Gestión de Empleados",
    "9. reportes.html - Análisis y Reportes",
    "10. styles.css - Estilos Personalizados",
    "11. Guía de Implementación",
    "12. Conclusiones y Recomendaciones"
]

for contenido in contenidos:
    elements.append(Paragraph(f"• {contenido}", styles['Normal']))

elements.append(PageBreak())

# SECCIÓN 1: INTRODUCCIÓN
elements.append(Paragraph("1. Introducción General", heading_style))
intro = """
El Sistema Bar POS es una aplicación web completa diseñada para la gestión integral de un bar. 
El frontend está compuesto por 8 páginas HTML principales que trabajan en conjunto con una API backend 
desarrollada en Laravel. <br/><br/>

<b>Características principales:</b><br/>
• Autenticación basada en roles (Admin, Cajero, Cocinero)<br/>
• Dashboard con estadísticas en tiempo real<br/>
• Gestión completa de pedidos<br/>
• Control de inventario de productos<br/>
• Catálogo y gestión de cocteles<br/>
• Administración de empleados<br/>
• Sistema de reportes con gráficas<br/>
• Interfaz responsiva y moderna<br/>
• Interactividad con Alpine.js<br/>
"""
elements.append(Paragraph(intro, styles['Normal']))
elements.append(Spacer(1, 0.3*inch))

# SECCIÓN 2: LOGIN.HTML
elements.append(PageBreak())
elements.append(Paragraph("2. login.html - Página de Autenticación", heading_style))

login_desc = """
<b>Propósito:</b> Proporcionar un formulario de autenticación seguro y amigable para que los usuarios 
accedan al sistema con sus credenciales.<br/><br/>

<b>Características:</b><br/>
• Selector de rol (Admin, Cajero, Cocinero)<br/>
• Campos de email y contraseña validados<br/>
• Indicador visual de carga durante la autenticación<br/>
• Enlace para recuperar contraseña<br/>
• Diseño centrado y responsivo<br/>
• Validación en tiempo real con Alpine.js<br/><br/>

<b>Componentes principales:</b><br/>
<b>1. Selector de Roles:</b> Tres botones interactivos que permiten seleccionar el rol del usuario 
antes de iniciar sesión. El rol seleccionado se resalta visualmente.<br/><br/>

<b>2. Formulario de Autenticación:</b> Contiene dos campos principales:<br/>
   • Email: Campo de entrada de tipo email con validación<br/>
   • Contraseña: Campo de entrada enmascarado para seguridad<br/><br/>

<b>3. Botón de Envío:</b> Botón con estado de carga que muestra un spinner durante la autenticación.<br/><br/>

<b>Flujo de datos (Alpine.js):</b><br/>
• El usuario selecciona su rol haciendo clic en uno de los botones<br/>
• Ingresa sus credenciales en los campos de formulario<br/>
• Al hacer clic en "Iniciar Sesión", se validan los campos<br/>
• Si todo es válido, se simula una petición a la API (en producción sería real)<br/>
• Si la autenticación es exitosa, redirige al dashboard<br/>
"""
elements.append(Paragraph(login_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 3: BASE.HTML
elements.append(PageBreak())
elements.append(Paragraph("3. base.html - Plantilla Base", heading_style))

base_desc = """
<b>Propósito:</b> Servir como plantilla base que define la estructura común de todas las páginas 
del sistema (sidebar, navbar, layout general).<br/><br/>

<b>Estructura de Layout:</b><br/>
• Sidebar izquierdo fijo (264px): Navegación principal del sistema<br/>
• Navbar superior: Información del usuario y controles adicionales<br/>
• Área de contenido principal: Espacio flexible para el contenido específico de cada página<br/><br/>

<b>Sidebar - Navegación Principal:</b><br/>
El sidebar contiene los siguientes enlaces:<br/>
• Dashboard: Panel principal con estadísticas<br/>
• Pedidos: Gestión de pedidos de los clientes<br/>
• Productos: Inventario y gestión de productos<br/>
• Cocteles: Catálogo y recetas de cocteles<br/>
• Empleados: Administración del personal<br/>
• Reportes: Análisis y estadísticas<br/><br/>

<b>Navbar Superior:</b><br/>
• Botón de menú (toggle sidebar)<br/>
• Título de la página actual<br/>
• Menú de usuario con opciones de perfil y cierre de sesión<br/><br/>

<b>Modal Template:</b><br/>
Plantilla genérica de modal que puede ser reutilizada en diferentes páginas 
para crear diálogos de confirmación, formularios emergentes, etc.<br/>
"""
elements.append(Paragraph(base_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 4: DASHBOARD.HTML
elements.append(PageBreak())
elements.append(Paragraph("4. dashboard.html - Panel Principal", heading_style))

dashboard_desc = """
<b>Propósito:</b> Proporcionar una vista general del negocio con estadísticas clave y 
resumen de la actividad reciente.<br/><br/>

<b>Secciones principales:</b><br/><br/>

<b>1. Grid de Estadísticas (4 columnas):</b><br/>
• Ventas de Hoy: Muestra el total de ventas del día actual con porcentaje de cambio<br/>
• Pedidos Pendientes: Número de pedidos que requieren atención inmediata<br/>
• Productos Bajos: Cantidad de productos con stock bajo<br/>
• Cocteles Populares: Número de cocteles vendidos esta semana<br/><br/>

<b>2. Tabla de Últimos Pedidos:</b><br/>
Muestra los pedidos más recientes con información de:<br/>
   • ID del pedido<br/>
   • Mesa correspondiente<br/>
   • Monto total<br/>
   • Estado (Pendiente, En preparación, Completado)<br/>
   • Enlace a detalles del pedido<br/><br/>

<b>Datos de ejemplo (Alpine.js):</b><br/>
Los datos se almacenan en el estado de Alpine y se renderizan dinámicamente 
usando x-for y x-text para la interpolación de datos.<br/>
"""
elements.append(Paragraph(dashboard_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 5: PEDIDOS.HTML
elements.append(PageBreak())
elements.append(Paragraph("5. pedidos.html - Gestión de Pedidos", heading_style))

pedidos_desc = """
<b>Propósito:</b> Facilitar la creación, visualización y gestión de pedidos de mesas.<br/><br/>

<b>Funcionalidades principales:</b><br/><br/>

<b>1. Sistema de Filtros:</b><br/>
• Filtro por estado (Todos, Pendientes, En preparación, Completados)<br/>
• Búsqueda en tiempo real por número de mesa o ID de pedido<br/><br/>

<b>2. Grid de Pedidos:</b><br/>
Cada pedido se muestra como una tarjeta con:<br/>
   • Número de mesa<br/>
   • ID del pedido<br/>
   • Badge de estado con color apropiado<br/>
   • Lista de items ordenados<br/>
   • Total del pedido<br/>
   • Botones de acción (Editar, Ver detalles)<br/><br/>

<b>3. Modal de Nuevo Pedido:</b><br/>
Formulario emergente que contiene:<br/>
   • Selector de mesa<br/>
   • Grid de productos disponibles (clickeables)<br/>
   • Carrito de compras con items seleccionados<br/>
   • Total actualizado en tiempo real<br/>
   • Botones de guardar o cancelar<br/><br/>

<b>Lógica de Alpine.js:</b><br/>
• Gestión del estado de pedidos<br/>
• Gestión del carrito de compras<br/>
• Cálculo automático de totales<br/>
• Validaciones antes de guardar<br/>
• Filtrado y búsqueda en tiempo real<br/>
"""
elements.append(Paragraph(pedidos_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 6: PRODUCTOS.HTML
elements.append(PageBreak())
elements.append(Paragraph("6. productos.html - Inventario de Productos", heading_style))

productos_desc = """
<b>Propósito:</b> Administrar el inventario de productos disponibles en el bar.<br/><br/>

<b>Funcionalidades:</b><br/><br/>

<b>1. Sistema de Filtros:</b><br/>
• Filtro por categoría (Licores, Frutas, Otros)<br/>
• Búsqueda por nombre de producto<br/><br/>

<b>2. Tabla de Productos:</b><br/>
Columns principales:<br/>
   • ID: Identificador único<br/>
   • Nombre: Nombre del producto<br/>
   • Precio: Precio unitario<br/>
   • Stock: Cantidad disponible (con badge de color según nivel)<br/>
   • Categoría: Clasificación del producto<br/>
   • Unidad: Unidad de medida (botella, kg, unidad, etc.)<br/>
   • Acciones: Botones de editar y eliminar<br/><br/>

<b>3. Estados de Stock (color visual):</b><br/>
• Verde: Stock > 10 (Abundante)<br/>
• Amarillo: Stock entre 5 y 10 (Bajo)<br/>
• Rojo: Stock < 5 (Crítico)<br/><br/>

<b>4. Modal de Producto:</b><br/>
Formulario para crear o editar productos con campos:<br/>
   • Nombre del producto<br/>
   • Precio unitario<br/>
   • Cantidad en stock<br/>
   • Categoría<br/>
   • Unidad de medida<br/><br/>

<b>Funciones principales (Alpine.js):</b><br/>
• CRUD completo (Crear, Leer, Actualizar, Eliminar)<br/>
• Validación de formularios<br/>
• Filtrado dinámico<br/>
"""
elements.append(Paragraph(productos_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 7: COCTELES.HTML
elements.append(PageBreak())
elements.append(Paragraph("7. cocteles.html - Gestión de Cocteles", heading_style))

cocteles_desc = """
<b>Propósito:</b> Administrar el catálogo de cocteles con sus recetas e ingredientes.<br/><br/>

<b>Funcionalidades:</b><br/><br/>

<b>1. Visualización de Cocteles:</b><br/>
Grid de tarjetas que muestra:<br/>
   • Imagen del coctel (placeholder por defecto)<br/>
   • Nombre del coctel<br/>
   • Precio<br/>
   • Descripción breve<br/>
   • Lista de ingredientes con cantidades<br/>
   • Botones de acción (Editar, Eliminar)<br/><br/>

<b>2. Información de Ingredientes:</b><br/>
Cada ingrediente muestra:<br/>
   • Nombre del ingrediente<br/>
   • Cantidad requerida (ej: 60ml, 2 cdas, 5 hojas)<br/><br/>

<b>3. Modal de Coctel:</b><br/>
Formulario para crear/editar cocteles con:<br/>
   • Nombre del coctel<br/>
   • Precio<br/>
   • Descripción detallada<br/>
   • Sistema dinámico de agregación de ingredientes<br/>
   • Selector de ingredientes disponibles<br/>
   • Campo de cantidad para cada ingrediente<br/>
   • Botón para agregar ingredientes<br/>
   • Lista de ingredientes seleccionados con opción de eliminar<br/><br/>

<b>Gestión de Ingredientes:</b><br/>
• Permite agregar múltiples ingredientes al coctel<br/>
• Cada ingrediente puede ser eliminado individualmente<br/>
• Los ingredientes se seleccionan de la lista de productos disponibles<br/>
"""
elements.append(Paragraph(cocteles_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 8: EMPLEADOS.HTML
elements.append(PageBreak())
elements.append(Paragraph("8. empleados.html - Gestión de Empleados", heading_style))

empleados_desc = """
<b>Propósito:</b> Administrar el personal del bar incluyendo roles, estados y credenciales.<br/><br/>

<b>Funcionalidades:</b><br/><br/>

<b>1. Sistema de Filtros Avanzados:</b><br/>
• Filtro por rol (Admin, Cajero, Cocinero)<br/>
• Filtro por estado (Activo, Inactivo)<br/>
• Búsqueda por nombre o email<br/><br/>

<b>2. Tabla de Empleados:</b><br/>
Columns principales:<br/>
   • ID: Identificador del empleado<br/>
   • Nombre: Nombre completo<br/>
   • Email: Correo electrónico<br/>
   • Rol: Posición en el sistema (con badge de color)<br/>
   • Estado: Activo o Inactivo (badge de estado)<br/>
   • Fecha de Ingreso: Fecha de contratación<br/>
   • Teléfono: Número de contacto<br/>
   • Acciones: Editar o eliminar<br/><br/>

<b>3. Modal de Empleado:</b><br/>
Formulario con layout de 2 columnas:<br/>
   • Nombre completo<br/>
   • Email<br/>
   • Rol (select)<br/>
   • Estado (select)<br/>
   • Fecha de ingreso<br/>
   • Teléfono<br/>
   • Contraseña<br/>
   • Confirmación de contraseña<br/><br/>

<b>4. Validaciones:</b><br/>
• Verificación de que las contraseñas coincidan<br/>
• Validación de email<br/>
• Campos requeridos<br/>
"""
elements.append(Paragraph(empleados_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 9: REPORTES.HTML
elements.append(PageBreak())
elements.append(Paragraph("9. reportes.html - Análisis y Reportes", heading_style))

reportes_desc = """
<b>Propósito:</b> Proporcionar análisis detallados y visualización de datos comerciales mediante gráficas.<br/><br/>

<b>Funcionalidades:</b><br/><br/>

<b>1. Selectores de Fecha:</b><br/>
• Fecha de inicio<br/>
• Fecha de fin<br/>
• Botón para actualizar reportes (para futuros análisis con fechas específicas)<br/><br/>

<b>2. Grid de Estadísticas Resumidas (4 columnas):</b><br/>
• Ventas Totales: Monto total vendido en el período<br/>
• Pedidos: Número total de pedidos<br/>
• Ticket Promedio: Promedio de venta por pedido<br/>
• Productos Vendidos: Total de items vendidos<br/><br/>

<b>3. Gráficas (Chart.js):</b><br/><br/>

<b>a) Ventas por Día (Gráfica de líneas):</b><br/>
   • Eje X: Días de la semana<br/>
   • Eje Y: Monto en dólares<br/>
   • Muestra la tendencia de ventas a lo largo de la semana<br/><br/>

<b>b) Ventas por Categoría (Gráfica de barras):</b><br/>
   • Eje X: Categorías de productos<br/>
   • Eje Y: Monto de ventas<br/>
   • Compara el desempeño de diferentes categorías<br/><br/>

<b>c) Cocteles más Populares (Gráfica de dona):</b><br/>
   • Visualiza la proporción de ventas por coctel<br/>
   • Muestra los 5 cocteles más vendidos<br/><br/>

<b>4. Tabla de Ventas Recientes:</b><br/>
   • Fecha de la transacción<br/>
   • Mesa<br/>
   • Número de items<br/>
   • Monto total<br/><br/>

<b>5. Botones de Exportación:</b><br/>
   • Exportar a Excel (para futura implementación)<br/>
   • Generar PDF (para futura implementación)<br/>
"""
elements.append(Paragraph(reportes_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 10: STYLES.CSS
elements.append(PageBreak())
elements.append(Paragraph("10. styles.css - Estilos Personalizados", heading_style))

styles_desc = """
<b>Propósito:</b> Proporcionar estilos CSS personalizados para complementar Tailwind CSS 
y mantener consistencia visual en toda la aplicación.<br/><br/>

<b>Variables CSS personalizadas:</b><br/>
Las siguientes variables de color se definen en :root:<br/>
• --primary-color: #4F46E5 (Indigo principal)<br/>
• --primary-dark: #4338CA (Indigo oscuro)<br/>
• --secondary-color: #10B981 (Verde)<br/>
• --accent-color: #8B5CF6 (Púrpura)<br/>
• --warning-color: #F59E0B (Naranja)<br/>
• --danger-color: #EF4444 (Rojo)<br/>
• --gray-dark: #1F2937<br/>
• --gray-medium: #6B7280<br/>
• --gray-light: #F3F4F6<br/><br/>

<b>Animaciones:</b><br/>
• .fade-in: Animación de entrada suave (0.3s)<br/><br/>

<b>Clases principales:</b><br/>
• .hover-scale: Amplía el elemento al pasar el mouse<br/>
• .card: Contenedor con sombra y efecto hover<br/>
• .btn-primary, .btn-secondary, .btn-danger: Estilos de botones<br/>
• .badge-success, .badge-warning, .badge-danger, .badge-info: Estados visuales<br/>
• .form-input: Estilos consistentes para inputs<br/>
• .table: Estilos para tablas responsivas<br/>
• .sidebar: Posicionamiento de barra lateral<br/>
• .navbar: Barra de navegación superior<br/>
• .modal-container y .modal-backdrop: Para modales<br/>
"""
elements.append(Paragraph(styles_desc, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 11: GUÍA DE IMPLEMENTACIÓN
elements.append(PageBreak())
elements.append(Paragraph("11. Guía de Implementación", heading_style))

implementacion = """
<b>Requisitos previos:</b><br/>
1. Servidor web (Apache con XAMPP, Nginx, etc.)<br/>
2. Laravel para el backend API<br/>
3. Base de datos MySQL<br/>
4. Navegador moderno con soporte para ES6+<br/><br/>

<b>Instalación y configuración:</b><br/><br/>

<b>Paso 1: Preparar el servidor</b><br/>
Asegúrese de que la carpeta frontend esté en C:\\xampp\\htdocs\\frontend (o equivalente en su servidor)<br/><br/>

<b>Paso 2: Estructura de carpetas</b><br/>
frontend/<br/>
├── login.html<br/>
├── base.html<br/>
├── dashboard.html<br/>
├── pedidos.html<br/>
├── productos.html<br/>
├── cocteles.html<br/>
├── empleados.html<br/>
├── reportes.html<br/>
└── styles.css<br/><br/>

<b>Paso 3: Configuración del backend</b><br/>
El frontend espera que el backend esté disponible en las siguientes rutas API:<br/>
• POST /api/login - Autenticación<br/>
• GET /api/dashboard - Datos del dashboard<br/>
• GET/POST /api/pedidos - Gestión de pedidos<br/>
• GET/POST /api/productos - Gestión de productos<br/>
• GET/POST /api/cocteles - Gestión de cocteles<br/>
• GET/POST /api/empleados - Gestión de empleados<br/>
• GET /api/reportes - Datos de reportes<br/><br/>

<b>Paso 4: Actualizar URLs en el código</b><br/>
En cada archivo HTML, reemplazar las referencias de datos simulados con peticiones reales a la API usando fetch.<br/>
Ejemplo actual (simulado):<br/>
this.loading = true;<br/>
setTimeout(() => { ... }, 1000);<br/><br/>

Debe ser reemplazado por (producción):<br/>
fetch('/api/login', {<br/>
  method: 'POST',<br/>
  headers: { 'Content-Type': 'application/json' },<br/>
  body: JSON.stringify({ email, password, role })<br/>
}).then(response => response.json())<br/>
  .then(data => { ... })<br/><br/>

<b>Paso 5: Pruebas</b><br/>
1. Abrir http://localhost/frontend/login.html<br/>
2. Intentar iniciar sesión<br/>
3. Verificar que la navegación funcione correctamente<br/>
4. Probar todas las funcionalidades CRUD<br/>
"""
elements.append(Paragraph(implementacion, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# SECCIÓN 12: CONCLUSIONES
elements.append(PageBreak())
elements.append(Paragraph("12. Conclusiones y Recomendaciones", heading_style))

conclusiones = """
<b>Resumen del proyecto:</b><br/>
El Sistema Bar POS es una aplicación web completa y funcional que proporciona todas las herramientas 
necesarias para gestionar eficientemente un bar. El frontend está bien estructurado, es responsivo y 
mantiene una experiencia de usuario consistente a lo largo de todas las páginas.<br/><br/>

<b>Puntos fuertes:</b><br/>
✓ Diseño moderno y responsivo usando Tailwind CSS<br/>
✓ Interactividad suave con Alpine.js<br/>
✓ Estructura clara y fácil de mantener<br/>
✓ Datos de ejemplo realistas para pruebas<br/>
✓ Validaciones en el cliente para mejorar UX<br/>
✓ Componentes reutilizables (modales, badges, etc.)<br/>
✓ Gráficas profesionales con Chart.js<br/>
✓ Control de acceso basado en roles<br/><br/>

<b>Recomendaciones para mejoras futuras:</b><br/><br/>

1. <b>Integración de Backend:</b><br/>
   - Conectar con la API de Laravel para datos en tiempo real<br/>
   - Implementar autenticación JWT<br/>
   - Sincronizar datos automáticamente<br/><br/>

2. <b>Funcionalidades adicionales:</b><br/>
   - Sistema de notificaciones en tiempo real (WebSocket)<br/>
   - Historial de cambios y auditoría<br/>
   - Exportación de reportes mejorada<br/>
   - Sistema de promociones y descuentos<br/>
   - Integración con sistemas de pago<br/><br/>

3. <b>Optimización de rendimiento:</b><br/>
   - Implementar lazy loading para imágenes<br/>
   - Minificación de CSS y JS<br/>
   - Caché de datos del cliente<br/>
   - Compresión de assets<br/><br/>

4. <b>Seguridad:</b><br/>
   - Implementar HTTPS obligatorio<br/>
   - Validación CSRF tokens<br/>
   - Rate limiting en la API<br/>
   - Encriptación de datos sensibles<br/><br/>

5. <b>Testing:</b><br/>
   - Pruebas unitarias con Jest<br/>
   - Pruebas de integración<br/>
   - Pruebas E2E con Cypress<br/><br/>

6. <b>Mantenibilidad:</b><br/>
   - Refactorización a componentes Web Components<br/>
   - Uso de un framework más robusto (Vue, React)<br/>
   - Documentación de API en OpenAPI/Swagger<br/>
   - Gestión de versiones del código<br/><br/>

<b>Conclusión:</b><br/>
El Sistema Bar POS proporciona una base sólida y escalable para la gestión de un negocio de bebidas. 
Con la implementación del backend y las mejoras sugeridas, se puede convertir en un producto robusto 
y profesional listo para el mercado.
"""
elements.append(Paragraph(conclusiones, styles['Normal']))

# Construcción del PDF
doc.build(elements)
print(f"✓ PDF generado exitosamente: {PDF_NAME}")
print(f"✓ Ubicación: {os.path.abspath(PDF_NAME)}")
