# Especificación de Diseño Detallado (Detailed Design)
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774  
**Fase Metodológica:** Diseño Detallado (Detailed Design) — Modelo de Cascada Pura  
**Proceso asociado:** ISO/IEC/IEEE 12207:2026 — Cláusula 6.4.5 (Proceso de Definición de Diseño)  
**Arquitectura de referencia:** SAD v1.0 — Aplicación Web Standalone 100% Cliente (Svelte SPA/PWA + IndexedDB)

---

## 1. Alineación con el Modelo de Cascada Pura y la Arquitectura

De acuerdo con el ciclo de vida en cascada pura establecido para el proyecto, esta fase de **Diseño Detallado (Detailed Design)** se ejecuta estrictamente después de haber completado y congelado el Diseño Arquitectónico (6.4.4). 

Este documento refina las decisiones arquitectónicas del baseline **SAD v1.0 (Aplicación Web Standalone 100% Cliente)**. La arquitectura original que contemplaba un backend Django y una base de datos PostgreSQL fue descartada mediante la decisión **ADR-01** para garantizar una disponibilidad del 100% (operación autónoma sin red) y eliminar integraciones con sistemas externos (SoS). Por tanto, todo el diseño aquí presentado se centra en la ejecución 100% del lado del cliente, persistiendo los datos localmente en **IndexedDB** y exportando directamente a archivos físicos `.pro` (JSON) y `.pdf` (PDF generado en cliente).

---

## 2. ISO/IEC/IEEE 12207:2026 — 6.4.5 Proceso de Definición de Diseño

### 2.1 Resultados Esperados del Proceso (Outcomes - 6.4.5.2)
Como resultado de la ejecución exitosa de este proceso, se logran los propósitos formales de la norma:
- **a)** Las características de diseño de cada elemento de software (módulos y componentes Svelte) están definidas detalladamente. *(Ref: Sección 3)*
- **b)** Los requisitos del sistema se han asignado a elementos específicos de software y almacenamiento local. *(Ref: Sección 7)*
- **c)** Las interfaces entre los elementos del sistema (llamadas locales y APIs del navegador) han sido completamente diseñadas. *(Ref: Sección 4 y 5.2)*
- **d)** Se han capturado y documentado los artefactos de diseño que guiarán la programación (UML, diagramas de comportamiento y wireframes). *(Ref: Secciones 3.1, 4, 6)*
- **e)** Se ha establecido la trazabilidad desde las decisiones de diseño hasta los requisitos funcionales (RF-01 a RF-13) y no funcionales (RNF-01 a RNF-06). *(Ref: Sección 7)*
- **f)** Se han identificado las decisiones de adquisición, desarrollo o reutilización de componentes. *(Ref: Sección 8)*
- **g)** Se ha verificado la disponibilidad de los habilitadores de diseño necesarios. *(Ref: Sección 9)*

### 2.2 Actividades y Tareas del Diseño (6.4.5.3)

#### a) Preparar la definición del diseño
- **Tarea 1:** Revisar la Especificación de Arquitectura del Sistema (SAD v1.0), asegurando la viabilidad técnica del stack estático Svelte SPA + IndexedDB + Service Worker.
- **Tarea 2:** Determinar tecnologías de diseño de bajo nivel (UML para componentes, JSON Schema para validación de datos, html2pdf.js para exportación e IndexedDB API para almacenamiento local).

#### b) Establecer los diseños de cada elemento del sistema
- **Tarea 1:** Diseñar las interfaces internas entre los componentes UI Svelte y los módulos de lógica local (`URLParser`, `ValLocal`, `DBLocal`, `GestorArchivos`).
- **Tarea 2:** Diseñar el modelo de datos local para IndexedDB, organizando los registros con índices para habilitar la clasificación por cliente.
- **Tarea 3:** Diseñar la lógica de comportamiento del editor, incluyendo los flujos de validación estricta en tiempo real según la norma ISO 24774.

#### c) Gestionar el diseño
- **Tarea 1:** Establecer este documento de diseño como la línea base congelada (`Baseline Design v1.0`) antes de iniciar la programación.
- **Tarea 2:** Asegurar que las validaciones y el rendimiento local cumplan con el RNF-03 (tiempo de respuesta menor a 2 segundos).

---

## 3. Artefactos de Diseño de Componentes y Módulos

### 3.1 Diagrama de Clases y Componentes UI (Svelte)

Muestra la jerarquía de los componentes y módulos JavaScript que se compilan en el bundle único del lado del cliente.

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
        +editarCliente(valor: string): void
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
        +generarPDF(nodoDOM: HTMLElement, opciones: object): void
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

### 3.2 Especificación Detallada de Módulos

#### A. Módulo: `URLParser`
- **Responsabilidad:** Leer el parámetro `?data=<base64>` de la URL en la carga inicial de la aplicación.
- **Entrada:** `window.location.search` (parámetros de URL).
- **Salida:** Objeto `ProcesoISO24774` deserializado, o `null` si no existe o es corrupto.
- **Operación:** Extrae la cadena Base64, la decodifica mediante `atob()`, interpreta el JSON y lo envía a `ValLocal` antes de hidratar el estado del editor.
- **Restricción:** Operación sincrónica e instantánea en la memoria local, libre de peticiones de red.

#### B. Módulo: `ValLocal`
- **Responsabilidad:** Validar en tiempo real que los datos del proceso cumplan estrictamente con el JSON Schema de la norma ISO 24774.
- **Entrada:** Objeto `ProcesoISO24774` en memoria.
- **Salida:** Objeto `ResultadoValidacion` (`{ valido: boolean, errores: string[] }`).
- **Operación:** Ejecuta las reglas de validación en tiempo real (nombre requerido, propósito con longitud mínima, al menos un resultado esperado y al menos una tarea por actividad).
- **Frecuencia:** Se invoca automáticamente tras cambios en la interfaz (con un debounce de 300ms) y de forma obligatoria antes de descargar un `.pro` o exportar a PDF.

#### C. Módulo: `DBLocal`
- **Responsabilidad:** Administrar el almacenamiento local persistente en el navegador usando IndexedDB.
- **Object Store:** `procesos` (clave primaria: `id`, índice: `cliente`).
- **Operación:** Métodos asíncronos (`guardar`, `cargar`, `listar`, `eliminar`) utilizando Promises.
- **Soporte Multicliente:** El índice `cliente` permite filtrar y recuperar de manera eficiente los procesos agrupados por el atributo `cliente`.

#### D. Módulo: `PDFService`
- **Responsabilidad:** Generar el archivo PDF maquetado institucionalmente y desencadenar su descarga.
- **Entrada:** Referencia al nodo DOM del editor e instrucciones de maquetación (orientación, márgenes).
- **Tecnología:** Emplea `html2pdf.js` en el lado del cliente.
- **Restricción:** Solo se invoca si `ValLocal` confirma que el proceso está completo y libre de errores.

#### E. Módulo: `GestorArchivos`
- **Responsabilidad:** Manejar la lectura y escritura de archivos físicos locales `.pro`.
- **Importación:** Usa `FileReader API` para leer archivos del disco del usuario, parsea a JSON y los valida antes de cargarlos.
- **Exportación:** Serializa el objeto del proceso, crea un `Blob` de tipo `application/json` y usa un enlace temporal `<a>` para forzar la descarga del archivo `.pro`.

---

## 4. Comportamiento del Sistema y Flujos de Trabajo

### 4.1 Diagrama de Flujo del Proceso de Usuario (UML Activity Diagram)
Define la lógica secuencial desde que el consultor interactúa con la interfaz web hasta la exportación o persistencia del proceso.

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

    Render --> Edicion[Consultor edita:\nNombre, Cliente, Propósito,\nResultados, Actividades, Tareas]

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

### 4.2 Diagrama de Máquina de Estados del Editor (UML State Machine)
Muestra los estados de la aplicación y la transición gobernada por el validador local de datos.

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

### 4.3 Diagrama de Secuencia: Ciclo de Carga e Hidratación por URL
Muestra el flujo de inicialización offline a través del descifrado de parámetros en la URL.

```mermaid
sequenceDiagram
    autonumber
    actor C as Consultor
    participant B as Navegador
    participant SW as Service Worker
    participant UP as URLParser
    participant VL as ValLocal
    participant EP as EditorProceso

    C->>B: Navega a URL (?data=eyJub21icmUi...)
    B->>SW: Solicita assets (HTML, JS, CSS)
    SW-->>B: Responde desde caché local (sin red)
    B->>UP: Inicializa URLParser
    UP->>UP: URLSearchParams.get('data') → atob() → JSON.parse()
    UP->>VL: validar(procesoDeserializado)
    VL-->>UP: { valido: true, errores: [] }
    UP->>EP: hidratar(procesoDeserializado)
    EP-->>C: Muestra el editor con el proceso cargado
```

### 4.4 Diagrama de Secuencia: Ciclo de Importación de Archivo `.pro`
Ilustra el proceso de apertura y carga de un archivo local.

```mermaid
sequenceDiagram
    autonumber
    actor C as Consultor
    participant GA as GestorArchivos
    participant VL as ValLocal
    participant EP as EditorProceso
    participant DB as DBLocal

    C->>GA: Selecciona archivo .pro desde disco
    GA->>GA: FileReader.readAsText(file)
    GA->>GA: JSON.parse(contenido)
    GA->>VL: validar(objetoJSON)
    alt Archivo corrupto o inválido
        VL-->>GA: { valido: false, errores: [...] }
        GA-->>C: Muestra banner de error con inconsistencias
    else Archivo válido
        VL-->>GA: { valido: true }
        GA->>EP: dispatch('procesoImportado', proceso)
        EP-->>C: Renderiza el proceso en el workspace
        EP->>DB: autoGuardar(proceso, cliente)
        DB-->>EP: Guardado silencioso confirmado
    end
```

### 4.5 Diagrama de Secuencia: Ciclo de Exportación PDF
Describe la generación de documentos PDF directamente en el cliente.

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
    alt Proceso inválido o incompleto
        VL-->>EP: { valido: false, errores: [...] }
        EP-->>C: Resalta campos obligatorios vacíos
    else Proceso válido
        VL-->>EP: { valido: true }
        EP->>EP: Renderiza maquetación de impresión (CSS)
        EP->>PDF: generarPDF(nodoDOM, opcionesConfig)
        PDF->>PDF: html2pdf.js procesa DOM → Blob PDF
        PDF->>OS: URL.createObjectURL(blob) + descarga automática
        OS-->>C: Descarga de archivo .pdf completada
    end
```

---

## 5. Diccionario de Datos y Estructura de Interfaces

### 5.1 JSON Schema Estricto del Archivo `.pro`
Este esquema representa la definición oficial del archivo físico de transporte `.pro` y es evaluado en local por el motor `ValLocal`.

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
      "description": "Nombre del cliente al que pertenece el proceso. Clave de búsqueda en IndexedDB"
    },
    "nombre": {
      "type": "string",
      "minLength": 1,
      "description": "Nombre descriptivo del proceso"
    },
    "proposito": {
      "type": "string",
      "minLength": 10,
      "description": "El objetivo principal del proceso. Mínimo 10 caracteres"
    },
    "autor": {
      "type": "string",
      "description": "Nombre del consultor responsable del proceso"
    },
    "fecha_creacion": {
      "type": "string",
      "format": "date-time",
      "description": "Timestamp ISO 8601 de creación. Generado automáticamente"
    },
    "fecha_actualizacion": {
      "type": "string",
      "format": "date-time",
      "description": "Timestamp ISO 8601 de modificación"
    },
    "resultados_esperados": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "string",
        "minLength": 1
      },
      "description": "Lista de resultados esperados del proceso (mínimo 1)"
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
            "description": "Nombre de la actividad"
          },
          "tareas": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "minLength": 1
            },
            "description": "Lista de tareas de la actividad (mínimo 1)"
          }
        }
      },
      "description": "Lista de actividades asociadas"
    }
  }
}
```

### 5.2 Estructura de Datos de Interfaces Internas (TypeScript)

Contratos de datos en memoria para la comunicación interna entre componentes Svelte y servicios JavaScript:

```typescript
export interface ProcesoISO24774 {
  id: string;                       // Identificador UUID v4 autogenerado
  cliente: string;                  // Nombre de la empresa cliente
  nombre: string;                   // Nombre del proceso
  proposito: string;                // Propósito del proceso
  autor: string;                    // Nombre del autor/consultor
  fecha_creacion: string;           // ISO Timestamp
  fecha_actualizacion: string;      // ISO Timestamp
  resultados_esperados: string[];   // Lista de resultados
  actividades: Actividad[];         // Lista de actividades
}

export interface Actividad {
  nombre_actividad: string;         // Nombre de la actividad
  tareas: string[];                 // Tareas asociadas
}

export interface ResultadoValidacion {
  valido: boolean;                  // Indica si cumple el JSON Schema
  errores: string[];                // Detalle legible de las inconsistencias
}

export interface OpcionesPDF {
  orientacion: 'portrait' | 'landscape'; // Orientación de la página
  margen: number;                        // Margen en milímetros
  formato: 'a4' | 'letter';             // Formato del papel
}
```

---

## 6. Diseño de Interfaz de Usuario y Usabilidad

### 6.1 Wireframe Estructural de la Interfaz (Layout)
Disposición visual proyectada en la interfaz Svelte. Las barras de validación son dinámicas e informan inmediatamente del estado del proceso.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Editor de Procesos ISO/IEC/IEEE 24774                    [v1.0 📴] │
├────────────────────┬────────────────────────────────────────────────┤
│  CLIENTES          │  ÁREA DE TRABAJO                               │
│  ──────────────    │  ─────────────────────────────────────────     │
│  ▸ Empresa A (3)   │  METADATOS DEL PROCESO                        │
│  ▸ Empresa B (1)   │  Nombre:  [________________________]           │
│  ▸ Cliente:        │  Cliente: [________________________]           │
│                    │  Autor:   [________________________]           │
│  ──────────────    │  Propósito:                                    │
│  ACCIONES          │  [______________________________________]     │
│  [+ Nuevo]         │  [______________________________________]     │
│  [📂 Abrir .pro]   │                                               │
│  [💾 Guardar]      │  RESULTADOS ESPERADOS                         │
│  [📥 Export .pro]  │  • [Resultado 1___________________] [✕]      │
│  [🖨 Export PDF]   │  • [Resultado 2___________________] [✕]      │
│                    │  [+ Agregar resultado]                         │
│  ──────────────    │                                               │
│  VALIDACIÓN        │  ACTIVIDADES Y TAREAS                         │
│  ✅ Nombre         │  ┌─ Actividad 1 (Arrastrable ↕) ──────────┐  │
│  ✅ Propósito      │  │  - Tarea 1.1 [_______________] [✕]     │  │
│  ✅ Resultados     │  │  - Tarea 1.2 [_______________] [✕]     │  │
│  ⚠ Actividades    │  │  [+ Agregar tarea]                      │  │
│                    │  └─────────────────────────────────────────┘  │
│                    │  [+ Agregar actividad]                         │
└────────────────────┴────────────────────────────────────────────────┘
```

### 6.2 Estrategia de Usabilidad y Accesibilidad (RNF-01)
- **Abstracción del JSON:** El usuario nunca ve la estructura JSON interna del archivo `.pro`. Toda la interacción se realiza a través de formularios intuitivos y listas con controles gráficos.
- **Drag and Drop:** Las actividades y tareas se pueden reorganizar interactivamente arrastrando elementos mediante ratón o gestos táctiles.
- **Feedback Inmediato (Debounce):** Los errores de estructura se muestran inline en color rojo mientras el usuario escribe, con un retraso (debounce) de 300ms para evitar molestar visualmente.

---

## 7. Matriz de Trazabilidad de Requisitos

Esta matriz vincula los requisitos del sistema de la especificación **SyRS (v1.0)** con los módulos de diseño detallado y sus archivos de implementación física.

| ID Requisito | Descripción del Requisito del Sistema (SyRS 6.4.3) | Elemento de Diseño (6.4.5) | Módulo / Código |
|:---|:---|:---|:---|
| **RF-01** | Crear una nueva descripción de proceso. | `SidebarNav`, `EditorProceso` | `Sidebar.svelte`, `ProcessEditor.svelte` |
| **RF-02** | Registrar nombre, propósito y resultados esperados. | `MetadatosForm` | `MetadataForm.svelte` |
| **RF-03** | Crear, modificar y eliminar elementos del proceso. | `ArbolActividades`, `ItemTarea` | `ActivityTree.svelte`, `TaskItem.svelte` |
| **RF-04** | Asociar actividades al proceso. | `ArbolActividades` | `ActivityTree.svelte` |
| **RF-05** | Asociar tareas a actividades. | `ItemTarea` | `TaskItem.svelte` |
| **RF-06** | Reorganizar actividades y tareas. | `ArbolActividades` + `SortableJS` | `ActivityTree.svelte` |
| **RF-07** | Guardar archivos `.pro` basados en JSON. | `GestorArchivos` | `FileManager.js` (Blob API) |
| **RF-08** | Cargar archivos `.pro` y reconstruir la estructura. | `GestorArchivos` | `FileManager.js` (FileReader API) |
| **RF-09** | Impedir guardar procesos incompletos. | `ValLocal` | `validator.js` (`schema.json` + `ajv`) |
| **RF-10** | Generar vista previa del proceso. | `EditorProceso` (modo previsualización) | `ProcessEditor.svelte` |
| **RF-11** | Permitir impresión. | CSS Impresión | `@media print` en `global.css` |
| **RF-12** | Exportar a PDF. | `PDFService` | `PDFService.js` (`html2pdf.js`) |
| **RF-13** | Seleccionar orientación vertical u horizontal (PDF). | `PDFService` (opciones) | `PDFService.js` |
| **RNF-01**| El sistema deberá ser usable sin conocimientos de JSON. | UI Workspace Abstracción | `Layout.svelte`, `MetadataForm.svelte` |
| **RNF-02**| Compatibilidad con Chrome, Edge y Firefox. | Estándar HTML5/ES6 | Web APIs nativas estándar |
| **RNF-03**| Tiempo de respuesta < 2s para operaciones de edición. | Svelte State Management | `svelte/store` (persistencia local RAM) |
| **RNF-04**| Conservación íntegra de la información almacenada. | `DBLocal` (IndexedDB) | `db.js` (autoguardado en IndexedDB) |
| **RNF-05**| Portabilidad de archivos `.pro` entre instalaciones. | `GestorArchivos` | `FileManager.js` (JSON Schema) |
| **RNF-06**| Facilidad de mantenimiento y ampliación. | Arquitectura de Componentes | Estructura modular de componentes Svelte |

---

## 8. Decisiones Make vs. Buy / Reutilización

### 8.1 Tabla de Decisiones

| Componente | Decisión | Tecnología / Origen | Justificación |
|---|---|---|---|
| Framework UI | **Reutilizar** | Svelte 4 + Vite | Generación de bundle estático ligero y reactivo, ideal para aplicaciones offline. |
| Motor de validación | **Reutilizar** + **Adaptar** | `ajv` + `schema.json` | Reutiliza un motor de validación optimizado en JS, adaptándolo con nuestro JSON Schema ISO 24774. |
| Persistencia local | **Reutilizar** | IndexedDB API | Estándar web en navegadores modernos que permite consultas indexadas sin red. |
| Generador de PDF | **Reutilizar** + **Adaptar** | `html2pdf.js` | Conversión directa del árbol DOM a documento PDF en el lado del cliente. |
| Drag & Drop | **Reutilizar** | `SortableJS` | Librería nativa y accesible para la ordenación física de actividades/tareas. |
| PWA / Service Worker | **Desarrollar** | Service Worker API | Desarrollado a medida para cachear los assets generados por Vite (Cache-First). |
| Lógica del Editor | **Desarrollar** | Svelte Components | Lógica de negocio a medida para la estructura jerárquica de procesos de la norma ISO 24774. |

### 8.2 Componentes Descartados (Respecto al diseño híbrido anterior)
- **Django Framework y PostgreSQL:** Descartados por requerir un servidor centralizado, lo que impedía garantizar una disponibilidad del 100% (violación de RNF-01).
- **Swagger / OpenAPI:** Al no existir endpoints de red, se sustituye por la definición de tipos de datos en la interfaz interna de JavaScript (`ProcesoISO24774`).
- **Autenticación en Servidor (`USUARIOS`):** Eliminado para simplificar la solución standalone; el aislamiento se gestiona mediante el perfil local de IndexedDB del navegador.

---

## 9. Habilitadores de Diseño y Entornos

### 9.1 Verificación de Habilitadores

| ID | Habilitador | Versión / Fuente | ¿Disponible? | Verificación |
|---|---|---|---|---|
| HD-01 | Node.js | v20 LTS (Entorno de build) | ✅ Sí | Disponible en la estación de desarrollo |
| HD-02 | Svelte | ^4.0 (NPM) | ✅ Sí | Descargable en build-time |
| HD-03 | `ajv` | ^8.0 (NPM) | ✅ Sí | Biblioteca integrada en el bundle |
| HD-04 | `html2pdf.js` | ^0.10 (NPM) | ✅ Sí | Biblioteca integrada en el bundle |
| HD-05 | IndexedDB API | Estándar W3C | ✅ Sí | Nativo en navegadores modernos |
| HD-06 | Service Worker API | Estándar W3C | ✅ Sí | Nativo en navegadores modernos (localhost/HTTPS) |

### 9.2 Entornos de Desarrollo y Build
- **Entorno Local:** Servidor de desarrollo de Vite levantado localmente mediante `npm run dev` en `http://localhost:5173`.
- **Compilación de Producción:** Ejecución del script `npm run build` que genera el directorio de distribución estática `/dist`.
- **Despliegue:** Copia directa del directorio `/dist` a un servidor de archivos estáticos (GitHub Pages, Vercel) o a un dispositivo de almacenamiento físico local (USB).

---

## 10. Gestión del Baseline de Diseño

Este documento constituye el **Baseline v1.0 del Diseño Detallado** para el Editor de Procesos Standalone. Queda congelado y aprobado de acuerdo con el ciclo de vida en cascada, sirviendo de referencia oficial y excluyente para el inicio de la fase de **Codificación y Depuración (Coding and Debugging)**.

---
*Documento estructurado conforme al proceso 6.4.5 Design Definition — ISO/IEC/IEEE 12207:2026*  
*Proyecto: Editor de Procesos ISO/IEC/IEEE 24774 | Baseline Design v1.0 | Junio 2026*
