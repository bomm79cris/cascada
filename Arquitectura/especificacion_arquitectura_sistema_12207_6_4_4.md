# Especificación de Arquitectura del Sistema (SAD)
**Proyecto:** Editor de Procesos según ISO/IEC/IEEE 24774  
**Procesos aplicados:** ISO/IEC/IEEE 12207:2026 (Cláusula 6.4.4)  
**Metodología de Desarrollo:** Cascada (Waterfall)  
**Arquitectura Seleccionada:** Aplicación Web Standalone 100% Cliente (Svelte SPA / PWA + IndexedDB)

---

## Verificación de Salidas del Proceso (Outcomes Checklist - 6.4.4.2)
Como resultado de la ejecución de este proceso, se asegura y documenta el cumplimiento de las salidas exigidas por la norma:
- `[x]` **a)** El espacio del problema es refinado con respecto a las preocupaciones y perspectivas de los stakeholders. *(Ref: Actividad b.1)*
- `[x]` **b)** Alineación de la arquitectura con políticas, directivas, objetivos y restricciones (ISO/IEC/IEEE 24774). *(Ref: Actividad b.2 y d.2)*
- `[x]` **c)** Conceptos, propiedades, características o restricciones asignados a entidades arquitectónicas. *(Ref: Actividad e.1 - Matriz)*
- `[x]` **d)** Las preocupaciones de los stakeholders (100% disponibilidad, ejecución por URL, multi-cliente sin dependencias) son atendidas por la arquitectura. *(Ref: Actividades b.1 y d.2)*
- `[x]` **e)** Trazabilidad de los elementos de la arquitectura a los requisitos clave del sistema establecida. *(Ref: Actividad e.1)*
- `[x]` **f)** Vistas y modelos de la arquitectura del sistema desarrollados. *(Ref: Actividad c.2 - Diagramas Mermaid)*
- `[x]` **g)** Elementos del sistema y sus interfaces mutuas (locales) identificados. *(Ref: Actividad c.3)*
- `[x]` **h)** Sistemas habilitadores o servicios necesarios disponibles. *(Ref: Actividad a.4 y a.5)*

---

## Actividades del Proceso de Definición de Arquitectura (6.4.4.3)
Para dar cumplimiento formal a la norma, el diseño arquitectónico se ejecutó a través de las siguientes cinco actividades principales:

### a) Preparar la definición de la arquitectura del sistema
1.  **Definir la hoja de ruta y estrategia:** Diseñar una arquitectura **100% del lado del cliente (Client-Side Standalone SPA)** con soporte offline mediante PWA (Service Workers). Al no existir un servidor de base de datos ni de backend, la herramienta garantiza una disponibilidad del **100%** de manera inherente.
2.  **Identificar y categorizar activos de arquitectura:** La estructura del archivo `.pro` (basada en el JSON Schema de la norma ISO 24774) se valida y maneja en memoria RAM y disco local.
3.  **Formalizar la gobernanza arquitectónica:** La validación estricta de conformidad con la ISO 24774 y la integridad del cargue/descargue se gobiernan localmente mediante un motor validador en JavaScript integrado en el frontend.
4.  **Identificar y planificar sistemas habilitadores:** Se requiere soporte de almacenamiento local del navegador (IndexedDB API) y un compilador de PDF del lado del cliente (`html2pdf.js` o `jsPDF`).

### b) Conceptualizar la arquitectura del sistema
1.  **Caracterizar el espacio del problema:** Los consultores necesitan registrar procesos para múltiples clientes directamente en terreno. No se permite integración con sistemas externos (SoS) ni dependencias de red, por lo que todo debe operar a nivel local. La carga de plantillas iniciales debe admitir ejecución directa por URL.
2.  **Establecer objetivos y criterios de éxito:**
    - Cero dependencias de servidores backend y bases de datos centralizadas.
    - Carga autónoma de datos decodificando URLs con parámetros Base64.
    - Validación y guardado local instantáneo (<1s) mediante IndexedDB.
    - Portabilidad completa utilizando la plantilla JSON del archivo `.pro`.
3.  **Sintetizar soluciones potenciales:** Se evaluó un backend Django + PostgreSQL, pero fue descartado por introducir puntos únicos de fallo que rompen la disponibilidad del 100% y añaden integraciones innecesarias. Se optó por una aplicación estática y local al 100%.
4.  **Formular arquitecturas candidatas:** Svelte PWA + IndexedDB + LocalStorage (100% Frontend).

### c) Elaborar la arquitectura del sistema
1.  **Seleccionar artefactos de arquitectura:** Vistas Lógicas, Vistas de Procesamiento (Secuencia) y Vistas de Despliegue Físico de un sistema standalone.
2.  **Desarrollar vistas y modelos:**

#### Vista Estructural Lógica (Diagrama de Componentes)
Muestra cómo todos los módulos lógicos (persistencia, validación y reportes) se ejecutan dentro del navegador del usuario.

```mermaid
graph TD
    subgraph Navegador [Capa Única - Navegador Web / PWA Cliente]
        direction TB 
        Svelte[Svelte UI Workspace]
        
        subgraph ModulosCore [Módulos Core del Sistema]
            URLParser[Parser de URL params]
            ValLocal[Validador de Conformidad ISO 24774]
            ImportExport[Gestor de Archivos .pro]
            PDFService[Generador PDF - html2pdf.js]
        end
        
        subgraph PersistenciaLocal [Persistencia de Datos Local]
            DBLocal[(IndexedDB / LocalStorage)]
        end
    end
    
    Usuario((Usuario)) -->|Interactúa / Carga URL| Svelte
    Svelte --> URLParser
    URLParser -->|Decodifica / Procesa JSON| ValLocal
    Svelte --> ValLocal
    Svelte --> ImportExport
    Svelte --> PDFService
    
    ImportExport -->|Carga / Descarga .pro| Disco[(Disco Local - Archivos)]
    PDFService -->|Descarga PDF| Disco
    
    Svelte <-->|Guarda borrador / Historial| DBLocal
```

#### Vista de Procesamiento (Diagrama de Secuencia - Flujo Standalone por URL)
Describe la secuencia de ejecución cuando se invoca la aplicación por URL, se valida y se exporta sin llamadas de red.

```mermaid
sequenceDiagram
    participant U as Usuario
    participant UI as Svelte UI (Cliente)
    participant VAL as Validador Local
    participant DB as IndexedDB (Borradores)
    participant D as Disco Local
    
    U->{UI}: Carga URL con ?data=eyJuYW1l... (Ejecución por URL)
    UI->>UI: URLParser detecta y decodifica Base64
    UI->>VAL: Solicita validación estricta de estructura
    VAL->>VAL: Verifica reglas ISO 24774 (Nombre, Propósito, Resultados)
    
    alt Datos inválidos / Corruptos
        VAL-->>UI: Retorna lista de errores del esquema
        UI-->>U: Muestra banner rojo de error con datos fallidos
    else Datos válidos
        VAL-->>UI: Validación Exitosa (Conformidad ISO 24774)
        UI->>DB: Guarda copia de trabajo localmente
        UI->>UI: Actualiza estado y renderiza árbol en pantalla
        UI-->>U: Habilita el editor y muestra el proceso cargado
    end
    
    U->>UI: Edita Actividades / Tareas (Asigna Cliente)
    UI->>DB: Guarda automáticamente (Borrador de trabajo)
    
    U->>UI: Clic en "Descargar archivo .pro"
    UI->>UI: Serializa datos a formato JSON (.pro)
    UI->>D: Descarga archivo físico local (Plantilla adecuada)
    
    U->>UI: Clic en "Exportar PDF"
    UI->>UI: Genera maquetación y renderiza con html2pdf
    UI->>D: Descarga documento PDF estructurado
```

#### Vista de Despliegue Físico (Infraestructura Estática)
Muestra cómo se distribuye la aplicación. Una vez descargada por primera vez, el Service Worker le permite arrancar de forma aislada.

```mermaid
graph LR
    subgraph DispositivoCliente [Dispositivo Cliente - PC / Tablet / Móvil]
        Nav[Navegador Web con Service Worker]
        CacheLoc[(Caché de Aplicación)]
        StorageLoc[(IndexedDB / LocalStorage)]
    end

    subgraph Distribucion [Distribución de Archivos Estáticos]
        CDN[CDN de Estáticos - GitHub Pages / Vercel / Local]
    end

    Nav -->|Petición HTTPS Inicial| CDN
    CDN -->|Envía index.html, app.js, style.css| Nav
    Nav -->|Instala en Caché Local| CacheLoc
    Nav <-->|Persistencia Local de Procesos| StorageLoc
```

> [!NOTE]
> **Aislamiento y Disponibilidad:** La aplicación funciona al 100% de manera offline tras descargarse la primera vez en el dispositivo cliente.


3.  **Definir fronteras e interfaces:** La frontera del sistema es el propio navegador. Las interfaces de salida son el sistema de archivos del sistema operativo para descargar documentos PDF y archivos `.pro`. No existen APIs de red externas.

### d) Evaluar la arquitectura del sistema
1.  **Definir criterios de evaluación:**
    - **Disponibilidad:** 100% garantizada gracias a la eliminación total de servidores backend.
    - **Integridad de datos:** Asegurada mediante validación local estricta antes de la persistencia e importación.
    - **Seguridad (Aislamiento SoS):** Al no enviar datos a través de la red, se garantiza la privacidad absoluta de los procesos y clientes levantados.
2.  **Analizar y evaluar entidades (ADRs):**
    - **ADR-01 (Adopción de Arquitectura Standalone 100% Cliente):** Se elimina Django y PostgreSQL del diseño para cumplir estrictamente con el requisito de SoS (sin integración con sistemas externos) y asegurar 100% de disponibilidad. Svelte compila a un bundle estático autónomo.
    - **ADR-02 (Persistencia con IndexedDB y Estructura por Clientes):** En lugar de base de datos relacional en la nube, el almacenamiento local se organiza en IndexedDB con un índice por la propiedad `cliente` en los objetos JSON guardados. Esto permite al consultor organizar y listar de forma local sus procesos agrupados por cliente.
3.  **Seleccionar arquitectura preferida:** Aplicación Web Standalone 100% Cliente.

### e) Gestionar los resultados de la arquitectura
1.  **Asignar requisitos a entidades arquitectónicas:**

| Requisito del Sistema (SyRS 6.4.3) | Entidad Arquitectónica Asignada |
| :--- | :--- |
| **RF-01, RF-02, RF-07** (Edición e Interfaz) | `Svelte UI Workspace` |
| **RF-03, RF-04** (Carga y Descarga de plantilla `.pro`) | `Svelte UI Workspace` + `ImportExport Engine` |
| **RF-05** (Ejecución por URL) | `URLParser` (Módulo del Cliente) |
| **RF-06** (Validación estricta ISO 24774) | `ValLocal` (Validador en JavaScript del Cliente) |
| **RF-08** (Exportación a PDF) | `PDFService` (Generador PDF html2pdf.js) |
| **RNF-01** (Disponibilidad 100%) | Arquitectura Standalone / Offline-First (PWA) |
| **RNF-02** (Ausencia de integraciones SoS) | Aislamiento 100% del lado del Cliente |
| **RNF-03** (Restricción Legal ISO 24774) | `ValLocal` (Esquema estricto) |
| **RNF-04** (Compatibilidad Multicliente) | `DBLocal` (Clasificación por propiedad 'cliente' en IndexedDB) |
| **RNF-05** (Rendimiento Reactivo < 1s) | Ejecución local en Svelte sin llamadas de red |

2.  **Capturar decisiones clave (Rationale):** Descartar un servidor de aplicaciones centralizado simplifica drásticamente el modelo de costos y mantenimiento de la empresa consultora, garantizando que el editor funcione siempre (frecuencia 100% disponible) incluso en ubicaciones remotas sin conectividad.
3.  **Mantener concordancia:** Las validaciones que antes se repartían entre cliente y servidor se han unificado y consolidado en el módulo local `ValLocal` para evitar redundancias de código.
4.  **Establecer línea base:** Este documento constituye el Baseline definitivo de la arquitectura física y lógica.
5.  **Coordinar uso de la arquitectura:** El modelo documentado servirá de guía directa para codificar el editor standalone.
