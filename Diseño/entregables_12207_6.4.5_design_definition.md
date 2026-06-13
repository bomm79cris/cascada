# Entregables del Proceso de Definición del Diseño del Sistema
## ISO/IEC/IEEE 12207:2026 — Cláusula 6.4.5 Design Definition Process

**Proyecto:** Editor de Procesos según ISO/IEC/IEEE 24774  
**Versión del Baseline:** 1.0  
**Fecha:** Junio 2026  
**Arquitectura de referencia:** SAD v1.0 — Aplicación Web Standalone 100% Cliente (Svelte SPA/PWA + IndexedDB)  
**Estado:** Baseline de Diseño Aprobado

> **Nota de adaptación arquitectónica:** Este documento de diseño detallado es consistente con el baseline arquitectónico aprobado en el proceso **6.4.4 System Architecture Definition** (SAD v1.0). El diseño fuente (DESIGN_3.md) contemplaba una arquitectura híbrida con backend Django y base de datos PostgreSQL, la cual fue descartada mediante **ADR-01** por introducir puntos únicos de fallo incompatibles con el requisito RNF-01 (disponibilidad 100%) y con la restricción RNF-02 (sin integraciones SoS). Todos los elementos de diseño de este documento reflejan la arquitectura **Standalone 100% Cliente** como único baseline válido.

---

## Tabla de Contenidos

1. [Propósito y Alcance del Proceso](#1-propósito-y-alcance-del-proceso)
2. [Outcome a — Características de Diseño de los Elementos del Sistema](#2-outcome-a--características-de-diseño-de-los-elementos-del-sistema)
3. [Outcome b — Asignación de Requisitos a Elementos de Diseño](#3-outcome-b--asignación-de-requisitos-a-elementos-de-diseño)
4. [Outcome c — Diseño de Interfaces entre Elementos del Sistema](#4-outcome-c--diseño-de-interfaces-entre-elementos-del-sistema)
5. [Outcome d — Artefactos de Diseño para Guiar la Implementación](#5-outcome-d--artefactos-de-diseño-para-guiar-la-implementación)
6. [Outcome e — Trazabilidad Diseño–Arquitectura–Requisitos](#6-outcome-e--trazabilidad-diseñoarquitecturarequisitos)
7. [Outcome f — Decisiones Make vs. Buy / Reutilizar](#7-outcome-f--decisiones-make-vs-buy--reutilizar)
8. [Outcome g — Habilitadores de Diseño Disponibles](#8-outcome-g--habilitadores-de-diseño-disponibles)
9. [Gestión y Línea Base del Diseño](#9-gestión-y-línea-base-del-diseño)
10. [Verificación de Conformidad con la Norma](#10-verificación-de-conformidad-con-la-norma)

---

## 1. Propósito y Alcance del Proceso

### 1.1 Propósito

El propósito del proceso **6.4.5 Design Definition** es traducir la arquitectura del sistema (SAD v1.0) en especificaciones de diseño detalladas que permitan el inicio directo de la fase de codificación. Este proceso define las características de cada elemento de software, sus interfaces internas, su comportamiento, su estructura de datos y las decisiones de fabricación o reutilización de componentes.

### 1.2 Relación con el Proceso Precedente

Este proceso toma como entrada el baseline del proceso **6.4.4 System Architecture Definition** y lo refina hasta el nivel de diseño de componentes, módulos y estructuras de datos. No introduce nuevos elementos arquitectónicos ni modifica las decisiones tomadas en el SAD.

### 1.3 Alineación con el Ciclo de Vida en Cascada

Conforme al modelo de ciclo de vida **Waterfall** adoptado por el proyecto, la fase de Diseño Detallado se ejecuta estrictamente después de haber congelado la Arquitectura del Sistema. Al aprobarse este baseline de diseño, el proyecto transita a la fase de **Codificación y Depuración (Coding and Debugging)**.

### 1.4 Stack Tecnológico Confirmado (Standalone 100% Cliente)

| Capa | Tecnología | Rol |
|---|---|---|
| Framework UI | Svelte (compilado a bundle estático) | Interfaz reactiva de edición de procesos |
| Persistencia local | IndexedDB API (nativa del navegador) | Almacenamiento de procesos por cliente |
| Validación | JavaScript (motor ValLocal embebido) | Validación del JSON Schema ISO 24774 |
| Exportación PDF | `html2pdf.js` (incluida en el bundle) | Generación de PDF del lado del cliente |
| URL Parsing | Web API nativa (`URLSearchParams`) | Decodificación de parámetros Base64 |
| PWA / Offline | Service Worker API (nativa del navegador) | Cache-First para operación sin red |
| Artefactos de salida | Archivos `.pro` (JSON) y `.pdf` | Portabilidad y entrega al cliente |

---

## 2. Outcome a — Características de Diseño de los Elementos del Sistema

> **Requisito normativo 6.4.5.2.a:** *"Las características de diseño de cada elemento del sistema están definidas."*

### 2.1 Diagrama de Clases y Componentes UI (Svelte)

Define la estructura de los componentes Svelte, sus responsabilidades y relaciones de composición. Todos los componentes son módulos del bundle estático; no existe un servidor que los sirva en tiempo de ejecución.

```mermaid
classDiagram
    class App {
        +iniciar()
        +registrarServiceWorker()
        +rutearVista()
    }

    class URLParser {
        -parametroData: string
        +extraerBase64(): string
        +deserializarJSON(base64: string): ProcesoISO24774
        +hidratar(editor: EditorProceso): void
    }

    class LayoutPrincipal {
        +renderizarSidebar(): void
        +renderizarWorkspace(): void
    }

    class SidebarNav {
        +listarProcesosCliente(cliente: string): ProcesoISO24774[]
        +seleccionarCliente(nombre: string): void
        +accionNuevo(): void
        +accionAbrir(): void
        +accionExportarPDF(): void
    }

    class GestorArchivos {
        +cargarArchivoPro(file: File): ProcesoISO24774
        +descargarArchivoPro(proceso: ProcesoISO24774): void
        +autoGuardarIndexedDB(proceso: ProcesoISO24774): void
    }

    class EditorProceso {
        -estadoProceso: ProcesoISO24774
        -erroresValidacion: string[]
        +validarEstructura(): boolean
        +actualizarCampo(campo: string, valor: any): void
        +obtenerEstado(): ProcesoISO24774
    }

    class MetadatosForm {
        +editarNombre(valor: string): void
        +editarPropósito(valor: string): void
        +editarResultados(lista: string[]): void
        +editarAutor(valor: string): void
    }

    class ArbolActividades {
        +agregarActividad(): void
        +eliminarActividad(idx: number): void
        +reordenarActividades(desde: number, hasta: number): void
    }

    class ItemTarea {
        +editarTexto(valor: string): void
        +eliminarTarea(): void
    }

    class ValLocal {
        -schema: JSONSchema
        +validar(proceso: ProcesoISO24774): ResultadoValidacion
        +obtenerErrores(): string[]
    }

    class DBLocal {
        -db: IDBDatabase
        +guardar(proceso: ProcesoISO24774, cliente: string): Promise~void~
        +listar(cliente: string): Promise~ProcesoISO24774[]~
        +cargar(id: string): Promise~ProcesoISO24774~
        +eliminar(id: string): Promise~void~
    }

    class PDFService {
        +generarPDF(nodoDOM: HTMLElement, nombreArchivo: string): void
    }

    class ServiceWorkerManager {
        +registrar(): void
        +cachearAssets(): void
        +interceptarFetch(): void
    }

    App --> LayoutPrincipal
    App --> URLParser
    App --> ServiceWorkerManager
    LayoutPrincipal --> SidebarNav
    LayoutPrincipal --> EditorProceso
    URLParser --> EditorProceso
    SidebarNav --> DBLocal
    SidebarNav --> GestorArchivos
    EditorProceso --> MetadatosForm
    EditorProceso --> ArbolActividades
    EditorProceso --> ValLocal
    EditorProceso --> DBLocal
    EditorProceso --> PDFService
    ArbolActividades --> ItemTarea
    GestorArchivos --> DBLocal
```

### 2.2 Especificación Detallada de Módulos

#### Módulo: `URLParser`

| Atributo | Detalle |
|---|---|
| Responsabilidad | Leer el parámetro `?data=<base64>` de la URL al cargar la aplicación e hidratar el `EditorProceso` con el objeto deserializado |
| Entrada | `window.location.search` (string de la URL del navegador) |
| Salida | Objeto `ProcesoISO24774` válido o `null` si no existe el parámetro |
| Tecnología | `URLSearchParams` nativo + `atob()` (Web API estándar) |
| Restricción | No realiza ninguna petición de red. Todo el procesamiento ocurre en memoria del navegador |
| Error handling | Si el Base64 es inválido o el JSON no cumple el schema, despliega alerta y cancela la hidratación |

#### Módulo: `ValLocal`

| Atributo | Detalle |
|---|---|
| Responsabilidad | Validar que un objeto `ProcesoISO24774` cumpla estrictamente el JSON Schema de la norma ISO 24774 embebido |
| Entrada | Objeto JavaScript en memoria representando un proceso |
| Salida | `{ valido: boolean, errores: string[] }` |
| Tecnología | Librería `ajv` (Another JSON Validator) embebida en el bundle estático |
| Restricción | El JSON Schema es inmutable en tiempo de ejecución; no puede ser modificado por el usuario |
| Cuándo se invoca | En tiempo real al editar campos (debounce 300ms) y obligatoriamente antes de cualquier guardado o exportación |

#### Módulo: `DBLocal`

| Atributo | Detalle |
|---|---|
| Responsabilidad | Gestionar la persistencia de procesos en IndexedDB del navegador, organizados por cliente |
| Object Store | `procesos` — clave primaria: `id` (UUID v4 generado en cliente) |
| Índice | `cliente` (string) — permite listar todos los procesos de un cliente específico |
| Operaciones | `guardar`, `listar`, `cargar`, `eliminar` (todas asíncronas vía `IDBRequest` / Promises) |
| Restricción | La validación con `ValLocal` debe pasar antes de invocar `guardar()` |
| Capacidad | Sin límite práctico para el volumen esperado (< 100 procesos por cliente) |

#### Módulo: `PDFService`

| Atributo | Detalle |
|---|---|
| Responsabilidad | Convertir la vista renderizada del proceso a un archivo PDF descargable |
| Tecnología | `html2pdf.js` v0.10+ (incluida en el bundle, sin dependencia de red) |
| Entrada | Referencia al nodo DOM del componente `EditorProceso` en modo vista previa |
| Salida | Descarga automática de un archivo `.pdf` al sistema de archivos del OS |
| Restricción | Solo se puede invocar tras pasar la validación de `ValLocal`; un proceso inválido no puede exportarse |

#### Módulo: `GestorArchivos`

| Atributo | Detalle |
|---|---|
| Responsabilidad | Manejar la carga de archivos `.pro` desde disco y la descarga de archivos `.pro` generados |
| Carga (importación) | `FileReader API` → parseo JSON → validación `ValLocal` → hidratación `EditorProceso` |
| Descarga (exportación) | Serialización JSON → `Blob` → `URL.createObjectURL` → descarga automática |
| Restricción | Ningún archivo transita por la red; toda operación es local entre el OS y el navegador |

---

## 3. Outcome b — Asignación de Requisitos a Elementos de Diseño

> **Requisito normativo 6.4.5.2.b:** *"Los requisitos del sistema han sido asignados a los elementos de diseño del sistema."*

### 3.1 Matriz de Asignación Requisitos → Elementos de Diseño

| ID Requisito | Descripción del Requisito | Módulo / Componente de Diseño | Artefacto de Implementación |
|---|---|---|---|
| RF-01 | Edición de campos de proceso ISO 24774 | `EditorProceso`, `MetadatosForm` | `ProcessEditor.svelte`, `MetadataForm.svelte` |
| RF-02 | Interfaz de usuario reactiva y accesible | `LayoutPrincipal`, `SidebarNav` | `Layout.svelte`, `Sidebar.svelte` |
| RF-03 | Carga de plantilla `.pro` desde archivo local | `GestorArchivos` | `FileManager.js` + `FileReader API` |
| RF-04 | Descarga del proceso editado como `.pro` | `GestorArchivos` | `FileManager.js` + `Blob API` |
| RF-05 | Ejecución e inicialización por URL con parámetro Base64 | `URLParser` | `URLParser.js` + `URLSearchParams API` |
| RF-06 | Validación estricta de conformidad ISO 24774 | `ValLocal` | `validator.js` (ajv + JSON Schema embebido) |
| RF-07 | Listado y selección de procesos por cliente | `SidebarNav`, `DBLocal` | `Sidebar.svelte` + IndexedDB índice `cliente` |
| RF-08 | Exportación del proceso como documento PDF | `PDFService` | `PDFService.js` + `html2pdf.js` |
| RNF-01 | Disponibilidad 100% (offline-capable) | `ServiceWorkerManager` + Arquitectura Standalone | `sw.js` (Cache-First) |
| RNF-02 | Sin integraciones SoS (sin llamadas de red en uso) | Todos los módulos | Restricción transversal: sin `fetch()` en runtime |
| RNF-03 | Conformidad legal ISO 24774 | `ValLocal` | JSON Schema oficial embebido en bundle |
| RNF-04 | Soporte multicliente en un dispositivo | `DBLocal` | IndexedDB object store indexado por `cliente` |
| RNF-05 | Rendimiento reactivo < 1s | `ValLocal` (debounce), `DBLocal` (async) | Sin red; todo en memoria o IndexedDB local |

### 3.2 Cobertura de Asignación

| Métrica | Valor |
|---|---|
| Total requisitos (RF + RNF) | 13 |
| Requisitos con módulo asignado | 13 / 13 |
| Requisitos con artefacto de implementación nombrado | 13 / 13 |
| Cobertura | **100%** |

---

## 4. Outcome c — Diseño de Interfaces entre Elementos del Sistema

> **Requisito normativo 6.4.5.2.c:** *"Las interfaces entre los elementos del sistema han sido diseñadas."*

### 4.1 Catálogo de Interfaces Internas de Diseño

Todas las interfaces son llamadas de función JavaScript en memoria o APIs nativas del navegador. No existe ninguna interfaz de red.

| ID | Interfaz | Tipo | Firma / Contrato |
|---|---|---|---|
| IFD-01 | `URLParser → EditorProceso` | Llamada de función (sync) | `hidratar(proceso: ProcesoISO24774): void` |
| IFD-02 | `EditorProceso → ValLocal` | Llamada de función (sync) | `validar(proceso: ProcesoISO24774): ResultadoValidacion` |
| IFD-03 | `ValLocal → EditorProceso` | Valor de retorno | `{ valido: boolean, errores: string[] }` |
| IFD-04 | `EditorProceso → DBLocal` | Llamada asíncrona (Promise) | `guardar(proceso: ProcesoISO24774, cliente: string): Promise<void>` |
| IFD-05 | `DBLocal → SidebarNav` | Llamada asíncrona (Promise) | `listar(cliente: string): Promise<ProcesoISO24774[]>` |
| IFD-06 | `GestorArchivos → EditorProceso` | Callback / evento Svelte | `dispatch('procesoImportado', proceso: ProcesoISO24774)` |
| IFD-07 | `EditorProceso → GestorArchivos` | Llamada de función (sync) | `descargarArchivoPro(proceso: ProcesoISO24774): void` |
| IFD-08 | `EditorProceso → PDFService` | Llamada de función (sync) | `generarPDF(nodo: HTMLElement, nombre: string): void` |
| IFD-09 | `PDFService → OS File System` | Blob API del navegador | `URL.createObjectURL(blob)` + `<a>.click()` (descarga) |
| IFD-10 | `ServiceWorkerManager → App` | Fetch intercept (async) | Cache-First: `caches.match(request)` → responde sin red |
| IFD-11 | `GestorArchivos → OS File System` | File API del navegador | `FileReader.readAsText(file)` (importación) |

### 4.2 Estructura de Datos Compartida: `ProcesoISO24774`

Esta es la estructura de datos central que fluye entre todos los módulos del sistema. Es el contrato de datos interno equivalente a lo que el Swagger/OpenAPI era en la arquitectura híbrida descartada.

```typescript
// Tipo TypeScript / JSDoc — Contrato de datos interno del sistema
interface ProcesoISO24774 {
  id: string;                       // UUID v4, generado en cliente al crear o importar
  cliente: string;                  // Nombre del cliente (clave de índice en IndexedDB)
  nombre: string;                   // Nombre descriptivo del proceso [REQUERIDO]
  proposito: string;                // Objetivo principal del proceso [REQUERIDO]
  autor: string;                    // Nombre del consultor responsable
  fecha_creacion: string;           // ISO 8601 timestamp
  fecha_actualizacion: string;      // ISO 8601 timestamp
  resultados_esperados: string[];   // Mínimo 1 resultado [REQUERIDO]
  actividades: Actividad[];         // Lista de actividades del proceso
}

interface Actividad {
  nombre_actividad: string;         // Nombre de la actividad [REQUERIDO]
  tareas: string[];                 // Mínimo 1 tarea [REQUERIDO]
}

interface ResultadoValidacion {
  valido: boolean;
  errores: string[];                // Lista de rutas y mensajes de error ISO 24774
}
```

### 4.3 Diagrama de Secuencia Detallado — Ciclo de Carga por URL

Describe la interacción a bajo nivel entre módulos cuando el usuario abre la aplicación mediante una URL con parámetro `?data=<base64>`.

```mermaid
sequenceDiagram
    autonumber
    actor C as Consultor
    participant B as Navegador
    participant SW as Service Worker
    participant UP as URLParser
    participant VL as ValLocal
    participant EP as EditorProceso
    participant DB as DBLocal (IndexedDB)

    C->>B: Navega a URL (?data=eyJub21icmUi...)
    B->>SW: Solicita assets (HTML, JS, CSS)
    SW-->>B: Responde desde caché local (sin red)
    B->>UP: Ejecuta URLParser al montar App
    UP->>UP: URLSearchParams.get('data') → atob() → JSON.parse()
    UP->>VL: validar(procesoDeserializado)
    VL-->>UP: { valido: true, errores: [] }
    UP->>EP: hidratar(procesoDeserializado)
    EP-->>C: Renderiza formulario con datos precargados
    C->>EP: Edita campos del proceso
    EP->>VL: validar(estadoActual) [debounce 300ms]
    VL-->>EP: { valido: true/false, errores: [...] }
    EP-->>C: Indica visualmente errores o confirmación
    C->>EP: Solicita "Guardar en dispositivo"
    EP->>VL: validar(estadoFinal) [validación obligatoria]
    VL-->>EP: { valido: true }
    EP->>DB: guardar(proceso, cliente)
    DB-->>EP: Promise resuelto (guardado < 1s)
    EP-->>C: Notificación de éxito
```

### 4.4 Diagrama de Secuencia Detallado — Ciclo de Exportación PDF

```mermaid
sequenceDiagram
    autonumber
    actor C as Consultor
    participant EP as EditorProceso
    participant VL as ValLocal
    participant PDF as PDFService
    participant OS as Sistema de Archivos OS

    C->>EP: Clic "Exportar PDF"
    EP->>VL: validar(estadoActual)
    alt Proceso inválido
        VL-->>EP: { valido: false, errores: [...] }
        EP-->>C: Muestra errores; bloquea exportación
    else Proceso válido
        VL-->>EP: { valido: true }
        EP->>EP: Renderizar vista previa (modo impresión)
        EP->>PDF: generarPDF(nodoDOM, nombreArchivo)
        PDF->>PDF: html2pdf.js procesa el DOM → Blob PDF
        PDF->>OS: URL.createObjectURL(blob) + <a>.click()
        OS-->>C: Descarga automática del archivo .pdf
    end
```

### 4.5 Diagrama de Secuencia Detallado — Ciclo de Importación de Archivo `.pro`

```mermaid
sequenceDiagram
    autonumber
    actor C as Consultor
    participant GA as GestorArchivos
    participant VL as ValLocal
    participant EP as EditorProceso
    participant DB as DBLocal (IndexedDB)

    C->>GA: Selecciona archivo .pro desde disco
    GA->>GA: FileReader.readAsText(file)
    GA->>GA: JSON.parse(contenido)
    GA->>VL: validar(objetoJSON)
    alt Archivo corrupto o no conforme con ISO 24774
        VL-->>GA: { valido: false, errores: [...] }
        GA-->>C: Alerta de error de importación con detalle
    else Archivo válido
        VL-->>GA: { valido: true }
        GA->>EP: dispatch('procesoImportado', proceso)
        EP-->>C: Renderiza el proceso importado para edición
        EP->>DB: autoGuardar(proceso, cliente) [silencioso]
        DB-->>EP: Promise resuelto
    end
```

---

## 5. Outcome d — Artefactos de Diseño para Guiar la Implementación

> **Requisito normativo 6.4.5.2.d:** *"Los artefactos de diseño que guiarán la programación han sido capturados y documentados."*

### 5.1 Diagrama de Proceso de Usuario (Flujo de Actividad)

Define el flujo completo desde la perspectiva del consultor, adaptado a la arquitectura Standalone (sin opción de guardado en servidor).

```mermaid
flowchart TD
    Inicio((Inicio)) --> Accion{¿Acción inicial?}

    Accion -->|Crear Nuevo| Nuevo[Inicializar ProcesoISO24774\nvacío en memoria RAM]
    Accion -->|Cargar .pro| Subir[GestorArchivos:\nFileReader.readAsText]
    Accion -->|URL con ?data=| CargarURL[URLParser:\natob + JSON.parse]

    Subir --> Validar1{ValLocal:\n¿JSON conforme\nISO 24774?}
    CargarURL --> Validar1
    Validar1 -->|No conforme| ErrorImport[Mostrar errores de\nimportación al usuario]
    ErrorImport --> Accion
    Validar1 -->|Conforme| Render
    Nuevo --> Render[EditorProceso:\nRenderizar componentes Svelte]

    Render --> Edicion[Consultor edita:\nNombre, Propósito,\nResultados, Actividades, Tareas]

    Edicion --> ValidarRT{ValLocal:\n¿Conforme en\ntiempo real?}
    ValidarRT -->|Incompleto| MostrarErrores[Indicador visual inline\nen campos con error]
    MostrarErrores --> Edicion
    ValidarRT -->|Conforme| OpcionesGuardado

    OpcionesGuardado{Opciones de salida}
    OpcionesGuardado -->|Guardar en IndexedDB| GuardarDB[DBLocal.guardar\nproceso indexado por cliente]
    OpcionesGuardado -->|Descargar .pro| DescargarPro[GestorArchivos:\nBlob + descarga local]
    OpcionesGuardado -->|Exportar PDF| ExportarPDF[PDFService:\nhtml2pdf.js → descarga local]

    GuardarDB --> Fin((Fin))
    DescargarPro --> Fin
    ExportarPDF --> Fin
```

### 5.2 Diagrama de Máquina de Estados del Editor

Muestra los estados del sistema y las transiciones válidas en respuesta a acciones del usuario y resultados de validación.

```mermaid
stateDiagram-v2
    [*] --> Vacio : App cargada / Clic "Nuevo Proceso"
    [*] --> Cargando : Seleccionar archivo .pro o URL con ?data=

    Cargando --> Validando_Import : Archivo / Base64 leído
    Validando_Import --> EdicionActiva : ValLocal → válido
    Validando_Import --> ErrorImportacion : ValLocal → inválido
    ErrorImportacion --> [*] : Usuario descarta

    Vacio --> EdicionActiva : ProcesoISO24774 vacío inicializado

    state EdicionActiva {
        [*] --> Metadatos
        Metadatos --> ActividadesYResultados : Siguiente
        ActividadesYResultados --> Tareas : Agregar actividad
        Tareas --> Metadatos : Modificar metadatos
        Tareas --> ActividadesYResultados : Volver
    }

    EdicionActiva --> Validando_Salida : Solicitar Guardar / Exportar

    Validando_Salida --> EdicionActiva : ValLocal → falla de regla\n(ej. sin Propósito)
    Validando_Salida --> Consolidado : ValLocal → válido

    Consolidado --> GenerandoPDF : Solicita Exportar PDF
    Consolidado --> GuardandoDB : Solicita Guardar en IndexedDB
    Consolidado --> DescargandoPro : Solicita Descargar .pro

    GenerandoPDF --> EdicionActiva : PDF entregado al navegador
    GuardandoDB --> EdicionActiva : DBLocal confirmado < 1s
    DescargandoPro --> EdicionActiva : Archivo .pro descargado al OS
```

### 5.3 JSON Schema Estricto del Archivo `.pro` (Diccionario de Datos)

Este esquema es la **"ley" del sistema** y el único contrato de datos entre todos los módulos. Será embebido directamente en el bundle estático como módulo JavaScript y usado tanto por `ValLocal` en tiempo de edición como por `GestorArchivos` en la importación.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "iso24774-proceso-v1.0",
  "title": "Proceso ISO/IEC/IEEE 24774",
  "description": "Estructura estándar de un archivo .pro generado por el Editor de Procesos Standalone",
  "type": "object",
  "required": ["id", "cliente", "nombre", "proposito", "resultados_esperados"],
  "additionalProperties": false,
  "properties": {
    "id": {
      "type": "string",
      "format": "uuid",
      "description": "Identificador único generado en el cliente (UUID v4)"
    },
    "cliente": {
      "type": "string",
      "minLength": 1,
      "description": "Nombre del cliente al que pertenece el proceso. Clave de índice en IndexedDB"
    },
    "nombre": {
      "type": "string",
      "minLength": 1,
      "description": "Nombre descriptivo del proceso"
    },
    "proposito": {
      "type": "string",
      "minLength": 10,
      "description": "El objetivo principal del proceso. Mínimo 10 caracteres exigidos por la norma"
    },
    "autor": {
      "type": "string",
      "description": "Nombre del consultor responsable del proceso"
    },
    "fecha_creacion": {
      "type": "string",
      "format": "date-time",
      "description": "Timestamp ISO 8601 de creación. Generado automáticamente en el cliente"
    },
    "fecha_actualizacion": {
      "type": "string",
      "format": "date-time",
      "description": "Timestamp ISO 8601 de última modificación. Actualizado en cada guardado"
    },
    "resultados_esperados": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "minLength": 1
      },
      "description": "Lista de resultados tangibles al ejecutar el proceso. Mínimo 1 resultado requerido"
    },
    "actividades": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["nombre_actividad", "tareas"],
        "additionalProperties": false,
        "properties": {
          "nombre_actividad": {
            "type": "string",
            "minLength": 1,
            "description": "Nombre de la actividad del proceso"
          },
          "tareas": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "minLength": 1
            },
            "description": "Lista de tareas de la actividad. Mínimo 1 tarea por actividad"
          }
        }
      },
      "description": "Lista de actividades del proceso. Cada actividad tiene al menos 1 tarea"
    }
  }
}
```

### 5.4 Estructura del Proyecto (Árbol de Archivos)

Estructura de código fuente que guiará directamente la fase de codificación.

```
editor-procesos-iso24774/
├── public/
│   ├── index.html             # Entry point de la SPA
│   └── manifest.json          # Manifiesto PWA
├── src/
│   ├── App.svelte             # Raíz de la aplicación; registra SW y rutas
│   ├── lib/
│   │   ├── URLParser.js       # Módulo URLParser (extraerBase64, deserializarJSON)
│   │   ├── validator.js       # Módulo ValLocal (ajv + JSON Schema embebido)
│   │   ├── db.js              # Módulo DBLocal (IndexedDB CRUD + índice cliente)
│   │   ├── FileManager.js     # Módulo GestorArchivos (FileReader + Blob)
│   │   ├── PDFService.js      # Módulo PDFService (html2pdf.js wrapper)
│   │   └── schema.json        # JSON Schema ISO 24774 (embebido en bundle)
│   ├── components/
│   │   ├── Layout.svelte      # LayoutPrincipal (sidebar + workspace)
│   │   ├── Sidebar.svelte     # SidebarNav (listar clientes, acciones)
│   │   ├── ProcessEditor.svelte  # EditorProceso (orquestador de formularios)
│   │   ├── MetadataForm.svelte   # MetadatosForm (nombre, propósito, resultados)
│   │   ├── ActivityTree.svelte   # ArbolActividades (lista drag & drop)
│   │   └── TaskItem.svelte       # ItemTarea (edición y eliminación)
│   └── sw.js                  # Service Worker (Cache-First, lista de assets)
├── package.json
├── vite.config.js             # Configuración del compilador Svelte + Vite
└── svelte.config.js
```

### 5.5 Esquema de IndexedDB (Modelo de Datos Local)

Diseño del almacenamiento en IndexedDB que reemplaza formalmente al ERD PostgreSQL del diseño original, adaptado a la arquitectura Standalone.

```
Base de datos: "EditorISO24774DB"  (versión: 1)
│
└── Object Store: "procesos"
        Clave primaria: "id"  (UUID v4, generado en cliente, keyPath)
        Índices:
            ├── "cliente"  (keyPath: "cliente", unique: false)
            │     → Permite: DBLocal.listar(cliente) — filtra todos los procesos de un cliente
            └── "fecha_actualizacion"  (keyPath: "fecha_actualizacion", unique: false)
                  → Permite ordenar procesos por fecha de modificación

Estructura de cada registro (objeto almacenado):
{
  id:                   "uuid-v4-string",          // PK
  cliente:              "Empresa XYZ S.A.",        // Índice de búsqueda
  nombre:               "Proceso de Auditoría",
  proposito:            "Evaluar el cumplimiento...",
  autor:                "Luis Nieto",
  fecha_creacion:       "2026-06-10T14:30:00Z",
  fecha_actualizacion:  "2026-06-13T09:15:00Z",
  resultados_esperados: ["Informe de auditoría emitido", "..."],
  actividades: [
    {
      nombre_actividad: "Planificación",
      tareas: ["Definir alcance", "Identificar stakeholders"]
    }
  ]
}
```

### 5.6 Wireframe Estructural de la Interfaz (Layout)

Disposición visual proyectada de la interfaz standalone. El diseño es responsive y funciona sin conexión de red.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Editor de Procesos ISO/IEC/IEEE 24774                    [v1.0 📴] │
├────────────────────┬────────────────────────────────────────────────┤
│  CLIENTES          │  ÁREA DE TRABAJO                               │
│  ──────────────    │  ─────────────────────────────────────────     │
│  ▸ Empresa A (3)   │  METADATOS DEL PROCESO                        │
│  ▸ Empresa B (1)   │  Nombre: [________________________]           │
│  ▸ Empresa C (2)   │  Cliente:[________________________]           │
│                    │  Autor:  [________________________]           │
│  ──────────────    │  Propósito:                                   │
│  ACCIONES          │  [______________________________________]     │
│  [+ Nuevo]         │  [______________________________________]     │
│  [📂 Abrir .pro]   │                                               │
│  [💾 Guardar]      │  RESULTADOS ESPERADOS                         │
│  [📥 Export .pro]  │  • [Resultado 1___________________] [✕]      │
│  [🖨 Export PDF]   │  • [Resultado 2___________________] [✕]      │
│                    │  [+ Agregar resultado]                         │
│  ──────────────    │                                               │
│  VALIDACIÓN        │  ACTIVIDADES Y TAREAS                         │
│  ✅ Nombre         │  ┌─ Actividad 1 ──────────────────────────┐  │
│  ✅ Propósito      │  │  - Tarea 1.1 [_______________] [✕]     │  │
│  ✅ Resultados     │  │  - Tarea 1.2 [_______________] [✕]     │  │
│  ⚠ Actividades    │  │  [+ Agregar tarea]                      │  │
│                    │  └─────────────────────────────────────────┘  │
│                    │  [+ Agregar actividad]                         │
└────────────────────┴────────────────────────────────────────────────┘
```

---

## 6. Outcome e — Trazabilidad Diseño–Arquitectura–Requisitos

> **Requisito normativo 6.4.5.2.e:** *"La trazabilidad desde las decisiones de diseño hasta los elementos de la arquitectura y los requisitos del sistema está establecida."*

### 6.1 Matriz de Trazabilidad Completa

| ID Requisito | Entidad Arquitectónica (SAD 6.4.4) | Módulo de Diseño (6.4.5) | Componente de Código | ADR Relacionado |
|---|---|---|---|---|
| RF-01 | `Svelte UI Workspace` | `EditorProceso`, `MetadatosForm` | `ProcessEditor.svelte`, `MetadataForm.svelte` | — |
| RF-02 | `Svelte UI Workspace` | `LayoutPrincipal`, `SidebarNav` | `Layout.svelte`, `Sidebar.svelte` | — |
| RF-03 | `ImportExport Engine` | `GestorArchivos` (carga) | `FileManager.js` + `FileReader API` | — |
| RF-04 | `ImportExport Engine` | `GestorArchivos` (descarga) | `FileManager.js` + `Blob API` | — |
| RF-05 | `URLParser` | `URLParser` | `URLParser.js` + `URLSearchParams` | — |
| RF-06 | `ValLocal` | `ValLocal` | `validator.js` + `schema.json` (ajv) | ADR-03 |
| RF-07 | `Svelte UI Workspace` + `DBLocal` | `SidebarNav`, `DBLocal` | `Sidebar.svelte` + `db.js` | ADR-02 |
| RF-08 | `PDFService` | `PDFService` | `PDFService.js` + `html2pdf.js` | — |
| RNF-01 | Arquitectura Standalone + `Service Worker` | `ServiceWorkerManager` | `sw.js` (Cache-First) | ADR-01 |
| RNF-02 | Política Zero-Backend | Todos los módulos | Sin `fetch()` en runtime | ADR-01 |
| RNF-03 | `ValLocal` | `ValLocal` | `schema.json` ISO 24774 embebido | ADR-03 |
| RNF-04 | `DBLocal` | `DBLocal` | `db.js` índice `cliente` en IndexedDB | ADR-02 |
| RNF-05 | Ejecución local Svelte | `ValLocal` (debounce) + `DBLocal` (async) | `validator.js` + `db.js` | — |

### 6.2 Trazabilidad Vertical (Requisito → Arquitectura → Diseño → Código)

```
RF-05 (Ejecución por URL)
  └─► EA-02 URLParser (SAD 6.4.4 — Entidad Arquitectónica)
        └─► Módulo URLParser (6.4.5 — Diseño Detallado)
              └─► URLParser.js (artefacto de código)
                    └─► URLSearchParams.get('data') + atob() + JSON.parse()

RF-06 (Validación ISO 24774) + ADR-03
  └─► EA-03 ValLocal (SAD 6.4.4 — Entidad Arquitectónica)
        └─► Módulo ValLocal (6.4.5 — Diseño Detallado)
              └─► validator.js + schema.json (artefactos de código)
                    └─► ajv.validate(schema, objeto) → ResultadoValidacion

RNF-01 (Disponibilidad 100%) + ADR-01
  └─► EA-07 Service Worker + Arquitectura Standalone (SAD 6.4.4)
        └─► ServiceWorkerManager (6.4.5 — Diseño Detallado)
              └─► sw.js con estrategia Cache-First
                    └─► caches.match(request) || fetch(request) + cache.put()
```

---

## 7. Outcome f — Decisiones Make vs. Buy / Reutilizar

> **Requisito normativo 6.4.5.2.f:** *"Se han identificado las decisiones de adquisición, desarrollo o reutilización de los elementos del sistema."*

### 7.1 Matriz de Decisiones Make / Buy / Reutilizar

| Componente | Decisión | Tecnología / Fuente | Justificación |
|---|---|---|---|
| Framework UI | **Reutilizar** (Open Source) | Svelte 4 + Vite (NPM) | Compilación a bundle estático sin runtime en el cliente; reactivo sin virtual DOM |
| Motor de validación JSON Schema | **Reutilizar** (Open Source) + **Adaptar** | `ajv` v8 (NPM) + `schema.json` propio | `ajv` es el validador JSON Schema más rápido del ecosistema JS; el schema ISO 24774 es desarrollo interno |
| Persistencia local | **Reutilizar** (API nativa del navegador) | IndexedDB API (estándar W3C) | Disponible nativamente en todos los navegadores target; sin dependencia de librería |
| Generador de PDF | **Reutilizar** (Open Source) + **Adaptar** | `html2pdf.js` v0.10 (NPM) | Generación 100% en cliente; el layout institucional del PDF es desarrollo interno |
| PWA / Service Worker | **Desarrollar** | Service Worker API + `sw.js` propio | La estrategia Cache-First y la lista de assets a cachear son específicas de este proyecto |
| Lógica de validación ISO 24774 | **Desarrollar** (Desarrollo Interno) | `schema.json` + `validator.js` propios | No existe en el mercado un validador que encaje con las reglas de completitud del archivo `.pro` según ISO 24774 |
| Lógica de negocio del editor | **Desarrollar** (Desarrollo Interno) | Svelte components propios | La lógica de edición de procesos ISO 24774 (árbol de actividades, resultados, etc.) es 100% específica del dominio |
| Drag & Drop de actividades | **Reutilizar / Adaptar** | `SortableJS` (NPM) | Librería ligera y sin dependencias para reordenamiento de listas; adaptada a la estructura de `ArbolActividades` |
| URL Parser | **Desarrollar** (Desarrollo Interno) | `URLParser.js` propio + `URLSearchParams` nativo | La lógica de hidratación del editor desde Base64 es específica de este sistema |

### 7.2 Componentes Descartados Respecto al Diseño Original

Los siguientes componentes del diseño fuente (DESIGN_3.md) fueron descartados en la adaptación al baseline arquitectónico:

| Componente Descartado | Motivo (referencia al ADR) |
|---|---|
| Django REST Framework | Viola ADR-01: introduce backend como punto único de fallo |
| PostgreSQL + esquema JSONB | Viola ADR-01 y ADR-02: reemplazado por IndexedDB local |
| Autenticación de usuarios (`USUARIOS`) | Fuera del alcance SoS (RNF-02); sistema es monousuario local |
| Endpoints API REST (`/procesos/`) | No aplica en arquitectura Standalone; reemplazados por interfaces JS locales |
| `PDFGeneratorService` en Python | Reemplazado por `html2pdf.js` en el cliente (ADR-01) |
| `ProcesoCompletoSerializer` (Django) | Reemplazado por el JSON Schema embebido + `ajv` en el cliente (ADR-03) |

---

## 8. Outcome g — Habilitadores de Diseño Disponibles

> **Requisito normativo 6.4.5.2.g:** *"Los habilitadores necesarios para el diseño están disponibles."*

### 8.1 Verificación de Habilitadores de Diseño

| ID | Habilitador | Versión / Fuente | ¿Disponible? | Verificación |
|---|---|---|---|---|
| HD-01 | Node.js + NPM | v20 LTS (entorno de build) | ✅ Sí | Requerido solo en build-time; no es runtime |
| HD-02 | Svelte 4 | NPM `svelte@^4.0` | ✅ Sí | Open source; instalable con `npm install` |
| HD-03 | Vite (bundler) | NPM `vite@^5.0` | ✅ Sí | Genera el bundle estático final |
| HD-04 | `ajv` (JSON Schema validator) | NPM `ajv@^8.0` | ✅ Sí | Embebido en el bundle estático |
| HD-05 | `html2pdf.js` | NPM `html2pdf.js@^0.10` | ✅ Sí | Embebido en el bundle estático |
| HD-06 | `SortableJS` | NPM `sortablejs@^1.15` | ✅ Sí | Embebido en el bundle estático |
| HD-07 | IndexedDB API | Nativa del navegador (W3C) | ✅ Sí | Chrome 24+, Firefox 16+, Safari 10+, Edge 12+ |
| HD-08 | Service Worker API | Nativa del navegador (W3C) | ✅ Sí | Disponible con HTTPS o localhost |
| HD-09 | File API del navegador | Nativa del navegador (W3C) | ✅ Sí | Ampliamente disponible en todos los targets |
| HD-10 | Servidor de despliegue estático | CDN (GitHub Pages / Netlify) o USB | ✅ Sí | Solo requerido para la primera descarga |

### 8.2 Entornos de Desarrollo

| Entorno | Descripción | Estado |
|---|---|---|
| Desarrollo local | `npm run dev` (Vite dev server en `localhost:5173`) | Listo para inicio de codificación |
| Build de producción | `npm run build` → genera `/dist` (bundle estático) | Comando disponible |
| Despliegue | Copiar `/dist` a CDN / GitHub Pages / USB | Procedimiento documentado |
| Testing unitario | `vitest` para módulos JS (`ValLocal`, `DBLocal`, `URLParser`) | Configuración incluida en `vite.config.js` |

---

## 9. Gestión y Línea Base del Diseño

### 9.1 Control de Cambios del Diseño

| Versión | Fecha | Cambios |
|---|---|---|
| 0.1 | Mayo 2026 | Borrador inicial basado en DESIGN_3.md (arquitectura híbrida) |
| 0.9 | Junio 2026 | Adaptación completa a arquitectura Standalone (eliminación de Django, PostgreSQL, API REST) |
| **1.0** | **Junio 2026** | **Baseline aprobado — arquitectura Standalone 100% Cliente** |

### 9.2 Relación con Documentos del Proyecto

| Documento | Versión | Relación con este diseño |
|---|---|---|
| Especificación de Requisitos del Sistema (SyRS) | 1.0 | Fuente de todos los RF y RNF trazados en Sección 3 |
| Especificación de Arquitectura del Sistema (SAD) — 6.4.4 | 1.0 | Baseline de entrada; todos los módulos de diseño derivan de sus entidades |
| ADR-01: Adopción Standalone | — | Elimina Django y PostgreSQL del diseño |
| ADR-02: Persistencia IndexedDB | — | Define el esquema de almacenamiento local |
| ADR-03: Validación Local ValLocal | — | Define la estrategia de validación con JSON Schema embebido |

### 9.3 Paso a la Fase de Codificación

Al aprobarse este baseline de diseño, el proyecto transita formalmente a la fase de **Codificación y Depuración (Coding and Debugging)** conforme al modelo de ciclo de vida Waterfall. Los artefactos de entrada para los desarrolladores son:

- La estructura de archivos del proyecto (Sección 5.4)
- Las firmas de interfaz de cada módulo (Sección 4.1)
- El JSON Schema del archivo `.pro` (Sección 5.3)
- El esquema de IndexedDB (Sección 5.5)
- Los diagramas de secuencia detallados (Secciones 4.3, 4.4, 4.5)
- El wireframe de la interfaz (Sección 5.6)

---

## 10. Verificación de Conformidad con la Norma

### 10.1 Checklist de Outcomes — 6.4.5.2

| Outcome | Descripción (6.4.5.2) | ¿Cubierto? | Sección de este documento |
|---|---|---|---|
| **a** | Características de diseño de cada elemento del sistema definidas | ✅ Sí | Sección 2 (diagrama de clases + especificación de módulos) |
| **b** | Requisitos del sistema asignados a elementos de diseño | ✅ Sí | Sección 3 (matriz de asignación + cobertura 100%) |
| **c** | Interfaces entre elementos del sistema diseñadas | ✅ Sí | Sección 4 (catálogo de interfaces + 3 diagramas de secuencia) |
| **d** | Artefactos de diseño para guiar la programación capturados | ✅ Sí | Sección 5 (flujo, estados, schema, estructura de proyecto, wireframe) |
| **e** | Trazabilidad diseño ↔ arquitectura ↔ requisitos establecida | ✅ Sí | Sección 6 (matriz completa + trazabilidad vertical) |
| **f** | Decisiones Make / Buy / Reutilizar identificadas | ✅ Sí | Sección 7 (tabla de decisiones + componentes descartados) |
| **g** | Habilitadores de diseño disponibles verificados | ✅ Sí | Sección 8 (tabla de habilitadores + entornos de desarrollo) |

**Cobertura total: 7/7 outcomes cubiertos (100%)**

### 10.2 Checklist de Actividades — 6.4.5.3

| Actividad | Descripción (6.4.5.3) | ¿Ejecutada? | Evidencia |
|---|---|---|---|
| **a** | Preparar la definición del diseño | ✅ Sí | Sección 1 (revisión SAD, stack tecnológico confirmado) |
| **b** | Establecer los diseños de cada elemento | ✅ Sí | Secciones 2, 4, 5 (módulos, interfaces, artefactos) |
| **c** | Gestionar el diseño | ✅ Sí | Sección 9 (control de cambios, baseline, habilitadores) |

### 10.3 Declaración de Baseline

Este documento constituye el **Baseline v1.0 del Diseño Detallado** del Editor de Procesos ISO/IEC/IEEE 24774. Es consistente con el SAD v1.0 (proceso 6.4.4) y habilita el inicio formal de la fase de Codificación y Depuración.

---

*Documento generado conforme al proceso 6.4.5 Design Definition — ISO/IEC/IEEE 12207:2026*  
*Proyecto: Editor de Procesos ISO/IEC/IEEE 24774 | Baseline Design v1.0 | Junio 2026*  
*Arquitectura de referencia: SAD v1.0 — Standalone 100% Cliente (Svelte SPA/PWA + IndexedDB)*
