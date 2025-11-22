#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Generador de PDF con código fuente documentado del Sistema Bar POS
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted
from reportlab.lib import colors
from datetime import datetime
import os

PDF_NAME = "Bar_POS_Codigo_Fuente.pdf"

# Crear documento PDF
doc = SimpleDocTemplate(PDF_NAME, pagesize=letter,
                        rightMargin=40, leftMargin=40,
                        topMargin=50, bottomMargin=18)

elements = []
styles = getSampleStyleSheet()

# Estilo para código
code_style = ParagraphStyle(
    'CodeStyle',
    parent=styles['Normal'],
    fontName='Courier',
    fontSize=7,
    textColor=colors.HexColor('#1F2937'),
    backColor=colors.HexColor('#F3F4F6'),
    leftIndent=10,
    rightIndent=10,
    spaceAfter=6
)

title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=20,
    textColor=colors.HexColor('#4F46E5'),
    spaceAfter=20,
    alignment=1
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=12,
    textColor=colors.HexColor('#1F2937'),
    spaceAfter=10,
    spaceBefore=10
)

# Título
elements.append(Paragraph("Sistema Bar POS", title_style))
elements.append(Paragraph("Código Fuente Documentado", styles['Heading2']))
elements.append(Spacer(1, 0.2*inch))

info_text = f"<b>Fecha:</b> {datetime.now().strftime('%d de %B de %Y')} | <b>Versión:</b> 1.0"
elements.append(Paragraph(info_text, styles['Normal']))
elements.append(Spacer(1, 0.3*inch))

# CÓDIGO DE PRODUCTOS.HTML (PRINCIPAL)
elements.append(Paragraph("CÓDIGO FUENTE: productos.html", heading_style))

codigo_productos = '''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Productos - Bar POS System</title>
    
    <!-- Tailwind CSS: Framework de utilidades CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    
    <!-- Alpine.js: Framework reactivo ligero para JavaScript -->
    <script defer src="https://unpkg.com/alpinejs@3.x.x/dist/cdn.min.js"></script>
    
    <!-- Estilos personalizados -->
    <link rel="stylesheet" href="styles.css">
</head>
<body class="bg-gray-100">
    <!-- Sidebar (barra lateral de navegación) -->
    <div class="sidebar" x-data="{ isOpen: true }">
        <!-- Contenido del sidebar -->
    </div>

    <!-- Contenido principal con gestión de estado en Alpine.js -->
    <div class="ml-64 p-8" x-data="{
        /* Array con productos de ejemplo */
        productos: [
            { id: 1, nombre: 'Ron', precio: 50.00, stock: 15, 
              categoria: 'Licores', unidad: 'botella' },
            { id: 2, nombre: 'Vodka', precio: 45.00, stock: 8, 
              categoria: 'Licores', unidad: 'botella' }
        ],
        /* Categorías disponibles */
        categorias: ['Todos', 'Licores', 'Frutas', 'Otros'],
        /* Filtro seleccionado */
        categoriaSeleccionada: 'Todos',
        /* Búsqueda en tiempo real */
        busqueda: '',
        /* Control de modal */
        showModal: false,
        /* ID del producto en edición (null si es nuevo) */
        productoEditando: null,
        /* Datos del nuevo/editado producto */
        nuevoProducto: {
            nombre: '',
            precio: '',
            stock: '',
            categoria: '',
            unidad: ''
        },
        /* Función para limpiar el formulario */
        resetForm() {
            this.nuevoProducto = {
                nombre: '',
                precio: '',
                stock: '',
                categoria: '',
                unidad: ''
            };
            this.productoEditando = null;
        },
        /* Función para editar un producto */
        editarProducto(producto) {
            this.productoEditando = producto.id;
            this.nuevoProducto = {...producto};
            this.showModal = true;
        },
        /* Función para guardar (crear o actualizar) */
        guardarProducto() {
            if (this.productoEditando) {
                /* Actualizar producto existente */
                const index = this.productos.findIndex(
                    p => p.id === this.productoEditando
                );
                if (index !== -1) {
                    this.productos[index] = {
                        ...this.nuevoProducto, 
                        id: this.productoEditando
                    };
                }
            } else {
                /* Crear nuevo producto */
                this.productos.push({
                    id: this.productos.length + 1,
                    ...this.nuevoProducto
                });
            }
            this.showModal = false;
            this.resetForm();
        },
        /* Función para eliminar con confirmación */
        eliminarProducto(id) {
            if (confirm('¿Está seguro de eliminar este producto?')) {
                this.productos = this.productos.filter(p => p.id !== id);
            }
        }
    }">
        <!-- Navbar superior -->
        <nav class="navbar mb-8 px-4 py-3">
            <div class="flex items-center justify-between">
                <div class="flex items-center">
                    <button @click="isOpen = !isOpen" class="text-gray-500">
                        <!-- Icono de menú -->
                    </button>
                    <h2 class="ml-4 text-xl font-semibold">Productos</h2>
                </div>
                <!-- Botón para nuevo producto -->
                <button @click="showModal = true; resetForm()" class="btn-primary">
                    Nuevo Producto
                </button>
            </div>
        </nav>

        <!-- Contenido principal -->
        <main class="container mx-auto">
            <!-- Filtros: selector de categoría y búsqueda -->
            <div class="mb-6 grid grid-cols-1 md:grid-cols-3 gap-4">
                <!-- Filtro de categoría -->
                <div class="relative">
                    <select x-model="categoriaSeleccionada" class="form-input">
                        <template x-for="categoria in categorias" :key="categoria">
                            <option :value="categoria" x-text="categoria"></option>
                        </template>
                    </select>
                </div>
                
                <!-- Búsqueda en tiempo real -->
                <div class="relative md:col-span-2">
                    <input type="search" x-model="busqueda" 
                           placeholder="Buscar productos..." class="form-input pl-10">
                </div>
            </div>

            <!-- Tabla de productos con filtrado dinámico -->
            <div class="card">
                <div class="overflow-x-auto">
                    <table class="table">
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Nombre</th>
                                <th>Precio</th>
                                <th>Stock</th>
                                <th>Categoría</th>
                                <th>Unidad</th>
                                <th>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>
                            <!-- Renderizar productos filtrados -->
                            <template x-for="producto in productos.filter(p => 
                                (categoriaSeleccionada === 'Todos' || 
                                 p.categoria === categoriaSeleccionada) &&
                                (busqueda === '' || 
                                 p.nombre.toLowerCase()
                                  .includes(busqueda.toLowerCase()))
                            )" :key="producto.id">
                                <tr>
                                    <td x-text="producto.id"></td>
                                    <td x-text="producto.nombre"></td>
                                    <td x-text="'$' + producto.precio.toFixed(2)"></td>
                                    <!-- Stock con color dinámico según nivel -->
                                    <td>
                                        <span :class="{
                                            'badge badge-success': producto.stock > 10,
                                            'badge badge-warning': 
                                            producto.stock <= 10 && producto.stock > 5,
                                            'badge badge-danger': producto.stock <= 5
                                        }" x-text="producto.stock"></span>
                                    </td>
                                    <td x-text="producto.categoria"></td>
                                    <td x-text="producto.unidad"></td>
                                    <!-- Botones de acción -->
                                    <td>
                                        <div class="flex space-x-2">
                                            <button @click="editarProducto(producto)">
                                                Editar
                                            </button>
                                            <button @click="eliminarProducto(producto.id)">
                                                Eliminar
                                            </button>
                                        </div>
                                    </td>
                                </tr>
                            </template>
                        </tbody>
                    </table>
                </div>
            </div>
        </main>

        <!-- Modal para crear/editar producto -->
        <div x-show="showModal" class="fixed inset-0 z-50 overflow-y-auto" 
             style="display: none;">
            <div class="modal-backdrop" x-show="showModal" 
                 @click="showModal = false"></div>
            <div class="flex items-center justify-center min-h-screen p-4">
                <div class="modal-container" @click.away="showModal = false">
                    <div class="p-6">
                        <!-- Título dinámico -->
                        <h3 class="text-lg font-medium" 
                            x-text="productoEditando ? 
                            'Editar Producto' : 'Nuevo Producto'"></h3>

                        <!-- Formulario -->
                        <form @submit.prevent="guardarProducto">
                            <div class="space-y-4">
                                <!-- Campo: Nombre -->
                                <div>
                                    <label class="block text-sm font-medium">Nombre</label>
                                    <input type="text" x-model="nuevoProducto.nombre" 
                                           class="form-input mt-1" required>
                                </div>

                                <!-- Campo: Precio -->
                                <div>
                                    <label class="block text-sm font-medium">Precio</label>
                                    <input type="number" step="0.01" 
                                           x-model="nuevoProducto.precio" 
                                           class="form-input mt-1" required>
                                </div>

                                <!-- Campo: Stock -->
                                <div>
                                    <label class="block text-sm font-medium">Stock</label>
                                    <input type="number" x-model="nuevoProducto.stock" 
                                           class="form-input mt-1" required>
                                </div>

                                <!-- Campo: Categoría -->
                                <div>
                                    <label class="block text-sm font-medium">Categoría</label>
                                    <select x-model="nuevoProducto.categoria" 
                                            class="form-input mt-1" required>
                                        <option value="">Seleccione una categoría</option>
                                        <template x-for="categoria in categorias
                                          .filter(c => c !== 'Todos')" 
                                                  :key="categoria">
                                            <option :value="categoria" 
                                                    x-text="categoria"></option>
                                        </template>
                                    </select>
                                </div>

                                <!-- Campo: Unidad -->
                                <div>
                                    <label class="block text-sm font-medium">Unidad</label>
                                    <input type="text" x-model="nuevoProducto.unidad" 
                                           class="form-input mt-1" required>
                                </div>
                            </div>

                            <!-- Botones de acción -->
                            <div class="mt-6 flex justify-end space-x-3">
                                <button type="button" @click="showModal = false" 
                                        class="btn-secondary">
                                    Cancelar
                                </button>
                                <button type="submit" class="btn-primary">
                                    Guardar
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>'''

elements.append(Preformatted(codigo_productos, code_style))
elements.append(PageBreak())

# EXPLICACIÓN DE PATRONES UTILIZADOS
elements.append(Paragraph("PATRONES Y CONCEPTOS UTILIZADOS", heading_style))

patrones = """
<b>1. Reactividad con Alpine.js (x-data):</b><br/>
El atributo x-data="{ ... }" define el estado reactivo del componente. 
Cualquier propiedad dentro de este objeto es automaticamente sincronizada con el DOM.<br/><br/>

<b>2. Renderizado condicional (x-show, x-if):</b><br/>
• x-show: Muestra/oculta elementos usando CSS (display)<br/>
• x-if: Agrega/elimina elementos del DOM<br/><br/>

<b>3. Iteración (x-for):</b><br/>
Crea múltiples elementos basados en un array:<br/>
&lt;template x-for="item in items" :key="item.id"&gt;<br/>
  Renderiza cada item<br/>
&lt;/template&gt;<br/><br/>

<b>4. Binding de datos (x-model):</b><br/>
Sincroniza datos en dos direcciones entre el estado y los inputs:<br/>
&lt;input x-model="busqueda"&gt;<br/>
Cuando el usuario escribe, busqueda se actualiza automáticamente<br/><br/>

<b>5. Event listeners (@click, @submit):</b><br/>
Ejecutan funciones al ocurrir eventos:<br/>
@click="guardarProducto()"<br/>
@submit.prevent="guardarProducto()" (previene form submission por defecto)<br/><br/>

<b>6. Binding de atributos (:value, :class, :disabled):</b><br/>
Actualizan atributos dinámicamente:<br/>
:class="{ 'active': isActive }" (aplica clase si la condición es true)<br/>
:disabled="!isValido" (deshabilita si no es válido)<br/><br/>

<b>7. Interpolación de datos ({{ }}, x-text):</b><br/>
Muestra valores dinámicos:<br/>
{{ producto.nombre }}<br/>
x-text="producto.nombre" (alternativa más segura)<br/><br/>

<b>8. Métodos del componente:</b><br/>
Funciones definidas en x-data que manipulan el estado:<br/>
guardarProducto() { ... }<br/>
Se pueden llamar desde event listeners<br/>
"""

elements.append(Paragraph(patrones, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# ESTRUCTURA DE DATOS
elements.append(Paragraph("ESTRUCTURA DE DATOS", heading_style))

estructura = """
<b>Modelo de Producto:</b><br/>
<font face="Courier">{<br/>
  id: number,              /* Identificador único */<br/>
  nombre: string,          /* Nombre del producto */<br/>
  precio: number,          /* Precio unitario */<br/>
  stock: number,           /* Cantidad disponible */<br/>
  categoria: string,       /* Clasificación del producto */<br/>
  unidad: string           /* Unidad de medida */<br/>
}</font><br/><br/>

<b>Niveles de Stock:</b><br/>
• Stock > 10: Badge verde (badge-success)<br/>
• Stock 5-10: Badge amarillo (badge-warning)<br/>
• Stock < 5: Badge rojo (badge-danger)<br/>
"""

elements.append(Paragraph(estructura, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# FLUJO DE OPERACIONES
elements.append(Paragraph("FLUJO DE OPERACIONES CRUD", heading_style))

flujo = """
<b>CREATE (Crear):</b><br/>
1. Usuario hace clic en "Nuevo Producto"<br/>
2. Modal se abre con campos vacíos<br/>
3. Usuario llena el formulario<br/>
4. Hace clic en "Guardar"<br/>
5. guardarProducto() agrega nuevo item al array<br/>
6. Modal se cierra y tabla se actualiza automáticamente<br/><br/>

<b>READ (Leer):</b><br/>
1. Los productos se renderizan en la tabla<br/>
2. Se aplican filtros dinámicamente<br/>
3. Se muestra stock con color según nivel<br/>
4. Los datos se actualizan en tiempo real<br/><br/>

<b>UPDATE (Actualizar):</b><br/>
1. Usuario hace clic en "Editar" en una fila<br/>
2. editarProducto() asigna el ID y datos al formulario<br/>
3. Modal se abre con datos precargados<br/>
4. Usuario modifica los campos<br/>
5. Hace clic en "Guardar"<br/>
6. Se busca el index del producto y se actualiza<br/>
7. Tabla se renderiza con los cambios<br/><br/>

<b>DELETE (Eliminar):</b><br/>
1. Usuario hace clic en "Eliminar"<br/>
2. Se muestra un confirm() del navegador<br/>
3. Si confirma, se filtra el array excluyendo ese producto<br/>
4. Tabla se actualiza automáticamente<br/>
"""

elements.append(Paragraph(flujo, styles['Normal']))
elements.append(PageBreak())

# INTEGRACIÓN CON BACKEND
elements.append(Paragraph("INTEGRACIÓN CON BACKEND (Laravel)", heading_style))

integracion = """
<b>Configuración actual:</b> Los datos son almacenados en memoria del navegador (estado local).
En producción, deben ser persistidos en una API Backend.<br/><br/>

<b>Ejemplo de guardarProducto() modificado para API:</b><br/><br/>

<font face="Courier" size="8">
async guardarProducto() {<br/>
  try {<br/>
    const endpoint = this.productoEditando<br/>
      ? `/api/productos/${this.productoEditando}`<br/>
      : '/api/productos';<br/>
<br/>
    const method = this.productoEditando ? 'PUT' : 'POST';<br/>
<br/>
    const response = await fetch(endpoint, {<br/>
      method: method,<br/>
      headers: {<br/>
        'Content-Type': 'application/json',<br/>
        'Authorization': `Bearer ${token}`<br/>
      },<br/>
      body: JSON.stringify(this.nuevoProducto)<br/>
    });<br/>
<br/>
    const data = await response.json();<br/>
<br/>
    if (response.ok) {<br/>
      /* Actualizar lista local */<br/>
      await this.cargarProductos();<br/>
      this.showModal = false;<br/>
      this.resetForm();<br/>
    } else {<br/>
      console.error('Error:', data.message);<br/>
    }<br/>
  } catch (error) {<br/>
    console.error('Error en la petición:', error);<br/>
  }<br/>
}<br/>
</font><br/><br/>

<b>Rutas API esperadas:</b><br/>
• GET /api/productos - Obtener lista de productos<br/>
• GET /api/productos/{id} - Obtener un producto<br/>
• POST /api/productos - Crear nuevo producto<br/>
• PUT /api/productos/{id} - Actualizar producto<br/>
• DELETE /api/productos/{id} - Eliminar producto<br/>
"""

elements.append(Paragraph(integracion, styles['Normal']))
elements.append(Spacer(1, 0.2*inch))

# RECOMENDACIONES
elements.append(Paragraph("BUENAS PRÁCTICAS Y RECOMENDACIONES", heading_style))

recomendaciones = """
<b>✓ Implementado correctamente:</b><br/>
• Validación en el lado del cliente<br/>
• Confirmación antes de eliminar<br/>
• Manejo dinámico del estado<br/>
• Filtrado y búsqueda eficiente<br/>
• Interfaz responsiva<br/><br/>

<b>→ Para mejorar:</b><br/>
• Agregar validaciones más robustas (regex para nombre, rango de precio)<br/>
• Implementar loading states durante peticiones API<br/>
• Agregar mensajes de error/éxito al usuario<br/>
• Implementar debounce en búsqueda para mejor rendimiento<br/>
• Agregar paginación para listas grandes<br/>
• Implementar caché de datos<br/>
• Agregar soporte para ordenamiento de columnas<br/>
• Implementar soft delete en lugar de eliminación inmediata<br/>
"""

elements.append(Paragraph(recomendaciones, styles['Normal']))
elements.append(Spacer(1, 0.3*inch))

# CONCLUSIÓN
elements.append(Paragraph("CONCLUSIÓN", heading_style))

conclusion = """
El código de productos.html demuestra un ejemplo completo de cómo implementar un CRUD moderno 
con Alpine.js. La estructura es clara, mantenible y fácil de extender. Con pequeñas modificaciones, 
puede ser conectado a un backend real para persistencia de datos.<br/><br/>

La combinación de Tailwind CSS para estilos y Alpine.js para interactividad proporciona 
una base sólida para aplicaciones web rápidas y responsivas sin necesidad de frameworks complejos.
"""

elements.append(Paragraph(conclusion, styles['Normal']))

# Construir PDF
doc.build(elements)
print(f"✓ PDF de código fuente generado: {PDF_NAME}")
print(f"✓ Ubicación: {os.path.abspath(PDF_NAME)}")
