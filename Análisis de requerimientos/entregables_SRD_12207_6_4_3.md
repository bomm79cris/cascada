# Entregables del Proceso de Definición de Requisitos del Sistema
**Norma:** ISO/IEC/IEEE 12207:2017 — Cláusula 6.4.3 *System Requirements Definition Process*
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774
**Versión:** 1.0 — Baseline
**Estado:** Aprobado para congelamiento (Baseline Agreement)

---

## Introducción

El presente documento consolida los entregables formales que evidencian la ejecución completa del proceso **6.4.3 System Requirements Definition Process** del estándar ISO/IEC/IEEE 12207:2017. Cada entregable se vincula directamente a los *outcomes* (resultados esperados) definidos en la cláusula **6.4.3.2** y a las actividades de la cláusula **6.4.3.3**.

Los entregables aquí presentados son derivados y transformados a partir del documento base de especificación de requisitos del proyecto.

---

## ENTREGABLE 1 — Descripción del Sistema (Outcome a)

> **Outcome 6.4.3.2.a:** *"A system description, including the interfaces, functions, and boundaries of the system, is defined."*

### 1.1 Descripción General del Sistema

| Atributo | Descripción |
| :--- | :--- |
| **Nombre del Sistema** | Editor de Procesos Standalone |
| **Tipo** | Aplicación web de cliente único (*standalone*, sin backend) |
| **Dominio de aplicación** | Gestión y descripción de procesos según ISO/IEC/IEEE 24774 |
| **Plataforma de ejecución** | Navegador web (Chrome, Edge, Firefox) |
| **Modelo de despliegue** | Archivo(s) estáticos servidos localmente o desde un servidor web simple |

### 1.2 Funciones Principales del Sistema

El sistema provee las siguientes capacidades funcionales de alto nivel:

1. **Gestión de descripciones de procesos:** Crear, editar y eliminar descripciones de procesos con nombre, propósito y resultados esperados.
2. **Gestión de elementos estructurados:** Crear, modificar, eliminar y reorganizar actividades y tareas dentro de un proceso.
3. **Persistencia local de datos:** Guardar y cargar descripciones de procesos en archivos `.pro` (formato JSON interno).
4. **Validación de integridad:** Impedir el guardado de procesos incompletos mediante reglas de validación.
5. **Generación de documentos:** Generar vista previa, imprimir y exportar a PDF la descripción del proceso.
6. **Selección de formato de salida:** Permitir la elección de orientación vertical u horizontal en la exportación.

### 1.3 Límites (Fronteras) del Sistema

```
+----------------------------------------------------------+
|              SISTEMA: Editor de Procesos Standalone       |
|                                                           |
|   [Módulo de Edición] <---> [Módulo de Validación]        |
|         |                                                 |
|   [Módulo de Persistencia .pro]                           |
|         |                                                 |
|   [Módulo de Exportación PDF]                             |
|                                                           |
+----------------------------------------------------------+
          ^                              ^
          |                              |
    ENTRADA:                        SALIDA:
    - Interacción Usuario           - Alteración de la Vista Web
      (Teclado / Ratón)             - Archivo .pro (JSON)
    - Archivo .pro local            - Documento PDF
```

**Fuera del alcance (exclusiones explícitas):**

- Comunicación con servicios externos (APIs REST, bases de datos remotas, servicios cloud).
- Autenticación o control de acceso de usuarios.
- Sincronización o colaboración en tiempo real entre múltiples usuarios.
- Gestión de versiones de archivos `.pro`.

### 1.4 Interfaces del Sistema

| Tipo de Interfaz | Descripción |
| :--- | :--- |
| **Interfaz de Usuario (UI)** | Aplicación web interactiva accesible desde un navegador. No requiere conocimientos de JSON por parte del usuario. |
| **Interfaz de Entrada de Archivos** | Selección de archivos `.pro` desde el sistema de archivos local del usuario mediante diálogo del navegador. |
| **Interfaz de Salida de Archivos** | Descarga de archivos `.pro` y documentos PDF al sistema de archivos local del usuario. |
| **Interfaz de Impresión** | Uso de la API de impresión nativa del navegador (`window.print()`). |

---

## ENTREGABLE 2 — Requisitos del Sistema (Outcome b)

> **Outcome 6.4.3.2.b:** *"System requirements, including functional, performance, process, and non-functional requirements, and system constraints are defined."*

### 2.1 Requisitos Funcionales (RF)

Los requisitos funcionales especifican el comportamiento observable del sistema.

| ID | Requisito Funcional | Prioridad | Origen (REQ-STK) |
| :--- | :--- | :---: | :--- |
| **RF-01** | El sistema debe permitir crear una nueva descripción de proceso vacía. | Alta | REQ-STK-01 |
| **RF-02** | El sistema debe permitir registrar y editar el nombre, propósito y resultados esperados de una descripción de proceso. | Alta | REQ-STK-01 |
| **RF-03** | El sistema debe permitir crear, modificar y eliminar elementos del proceso (actividades, tareas, roles, artefactos, etc.) de acuerdo con la estructura definida por ISO/IEC/IEEE 24774. | Alta | REQ-STK-02 |
| **RF-04** | El sistema debe permitir asociar actividades al proceso principal. | Alta | REQ-STK-02 |
| **RF-05** | El sistema debe permitir asociar tareas a una actividad específica. | Alta | REQ-STK-02 |
| **RF-06** | El sistema debe permitir reorganizar el orden de actividades y tareas mediante arrastrar y soltar o controles de desplazamiento. | Media | REQ-STK-05 |
| **RF-07** | El sistema debe guardar la descripción del proceso en un archivo `.pro` cuyo contenido interno sea JSON válido. | Alta | REQ-STK-03 |
| **RF-08** | El sistema debe cargar un archivo `.pro` desde el sistema de archivos local y reconstruir íntegramente la estructura del proceso en la interfaz. | Alta | REQ-STK-04 |
| **RF-09** | El sistema debe impedir el guardado de una descripción de proceso que no cumpla con los elementos obligatorios definidos por la norma, mostrando mensajes de validación descriptivos. | Alta | REQ-STK-06, REQ-STK-07 |
| **RF-10** | El sistema debe generar una vista previa del proceso que muestre su estructura completa formateada para revisión. | Alta | REQ-STK-08 |
| **RF-11** | El sistema debe permitir enviar la vista previa generada a la impresora del sistema operativo. | Media | REQ-STK-08 |
| **RF-12** | El sistema debe exportar la descripción del proceso a un archivo PDF descargable. | Alta | REQ-STK-09 |
| **RF-13** | El sistema debe permitir al usuario seleccionar la orientación del documento de salida (vertical / horizontal) antes de exportar o imprimir. | Baja | REQ-STK-09 |

### 2.2 Requisitos No Funcionales (RNF)

Los requisitos no funcionales especifican las restricciones de calidad y los atributos del sistema.

| ID | Categoría | Requisito No Funcional | Métrica / Criterio de Aceptación |
| :--- | :--- | :--- | :--- |
| **RNF-01** | Usabilidad | El sistema debe ser operable sin que el usuario requiera conocimientos del formato JSON ni de las estructuras internas de almacenamiento. La GUI debe actuar como una barrera de abstracción total sobre el JSON. | Verificación mediante prueba de usuario con perfil no técnico. |
| **RNF-02** | Compatibilidad | El sistema debe ser compatible y funcionar correctamente en las versiones actuales estables de los navegadores Google Chrome, Microsoft Edge y Mozilla Firefox. | Ejecución de suite de pruebas en las tres plataformas sin errores. |
| **RNF-03** | Rendimiento *(CPM)* | El tiempo de respuesta del sistema para operaciones de edición (crear elemento, eliminar elemento, reorganizar) no debe superar los **2 segundos** en condiciones normales de uso. | Medición cronometrada en hardware de referencia bajo carga nominal. |
| **RNF-04** | Integridad de datos | La información almacenada en un archivo `.pro` debe recuperarse de forma íntegra y sin pérdida al ser cargada nuevamente por el sistema. | Prueba de ciclo completo: guardar → cerrar → cargar → comparar con original (hash SHA-256). |
| **RNF-05** | Portabilidad | Los archivos `.pro` generados en una instalación del sistema deben ser cargables correctamente en cualquier otra instalación del mismo sistema. | Prueba de portabilidad cruzada entre dos entornos distintos. |
| **RNF-06** | Mantenibilidad | El sistema debe estar desarrollado de forma modular, con código documentado, de modo que sea factible agregar nuevos tipos de elementos de proceso o nuevas reglas de validación sin reestructurar el núcleo de la aplicación. | Revisión de arquitectura y complejidad ciclomática del código fuente. |

### 2.3 Restricciones del Sistema

| ID | Restricción | Justificación |
| :--- | :--- | :--- |
| **RST-01** | El sistema debe operar completamente en el lado del cliente (navegador), sin requerir un servidor de aplicaciones o base de datos externa. | Garantizar disponibilidad del 100% sin dependencias de red (REQ-STK-06 / N6). |
| **RST-02** | El formato interno de persistencia de archivos `.pro` debe ser JSON. | Facilitar la portabilidad (RNF-05) y la mantenibilidad (RNF-06). |
| **RST-03** | La interfaz debe abstraer completamente la representación JSON al usuario final. | Cumplimiento de usabilidad (RNF-01). |
| **RST-04** | El proyecto se desarrolla bajo metodología en Cascada (Waterfall). Este documento de requisitos constituye una línea base congelada que no puede modificarse sin un proceso formal de control de cambios. | Cumplimiento del modelo de desarrollo acordado con los Stakeholders. |

---

## ENTREGABLE 3 — Medidas Críticas de Rendimiento / CPM (Outcome c)

> **Outcome 6.4.3.2.c:** *"Critical Performance Measures (CPM) by which technical achievement will be assessed are defined."*

Las Medidas de Rendimiento Críticas (CPM, *Critical Performance Measures*) constituyen los umbrales cuantitativos que el equipo de arquitectura y desarrollo **debe garantizar** como condición sine qua non de aceptación técnica del sistema.

### 3.1 Tabla de CPM Definidas

| ID CPM | Asociado a | Descripción | Umbral Crítico | Método de Medición |
| :--- | :--- | :--- | :---: | :--- |
| **CPM-01** | RNF-03 | Tiempo de respuesta máximo para operaciones de edición interactiva (crear, modificar, eliminar, reorganizar elementos). | **< 2 segundos** | Cronometrado automático en prueba funcional sobre hardware de referencia (Intel Core i5, 8 GB RAM, Chrome estable). |
| **CPM-02** | RNF-04 | Fidelidad de recuperación de datos: porcentaje de campos del proceso que se recuperan sin alteración tras un ciclo guardar/cargar. | **100%** | Comparación de hash SHA-256 del JSON original vs. el generado tras la carga. |
| **CPM-03** | RNF-02 | Cobertura de compatibilidad con navegadores objetivo. | **3/3 navegadores** (Chrome, Edge, Firefox) | Suite de pruebas de regresión ejecutada en cada navegador objetivo. |

### 3.2 Uso de CPM en el Proceso de Arquitectura

El CPM-01 (RNF-03, tiempo de respuesta) es la medida de rendimiento de mayor impacto sobre las decisiones de diseño. El proceso de Arquitectura del Sistema (**6.4.4**) debe considerar este umbral en sus análisis de *trade-off*, particularmente en las decisiones relativas a:

- Motor de renderizado y estrategia de actualización del DOM.
- Algoritmo de serialización/deserialización del JSON interno.
- Estrategia de gestión del estado de la aplicación.

---

## ENTREGABLE 4 — Análisis de Requisitos (Outcome d)

> **Outcome 6.4.3.2.d:** *"System requirements have been analyzed for correctness, testability, interaction, and impact on operational environment and context."*

### 4.1 Análisis de Atributos de Calidad de los Requisitos

Cada requisito fue evaluado contra los siguientes atributos de calidad exigidos por la norma:

| Atributo | Criterio Aplicado |
| :--- | :--- |
| **Corrección** | El requisito refleja fielmente la necesidad del Stakeholder. |
| **Verificabilidad** | Existe al menos un método de prueba concreto y ejecutable. |
| **Factibilidad** | El requisito es realizable dentro de las restricciones tecnológicas (navegador, sin backend). |
| **No ambigüedad** | El requisito tiene una sola interpretación posible. |
| **Singularidad** | El requisito no dicta la solución de implementación interna. |

### 4.2 Resultado del Análisis por Requisito

| ID | Correcto | Verificable | Factible | No Ambiguo | Singular | Observaciones |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| RF-01 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-02 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-03 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-04 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-05 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-06 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-07 | ✅ | ✅ | ✅ | ✅ | ✅ | El estándar JSON es tecnología abierta y verificable. |
| RF-08 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-09 | ✅ | ✅ | ✅ | ✅ | ✅ | Los elementos obligatorios deben definirse en el diseño. |
| RF-10 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RF-11 | ✅ | ✅ | ✅ | ✅ | ✅ | Dependiente de la API nativa del navegador. |
| RF-12 | ✅ | ✅ | ✅ | ✅ | ✅ | Factible mediante librería de generación PDF en cliente. |
| RF-13 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RNF-01 | ✅ | ✅ | ✅ | ✅ | ✅ | Verificable mediante prueba con usuario final. |
| RNF-02 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RNF-03 | ✅ | ✅ | ✅ | ✅ | ✅ | Umbral cuantitativo y medible. Designado como CPM-01. |
| RNF-04 | ✅ | ✅ | ✅ | ✅ | ✅ | Verificable mediante hash del archivo. |
| RNF-05 | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| RNF-06 | ✅ | ✅ | ✅ | ✅ | ✅ | Revisable mediante métricas de código fuente. |

### 4.3 Resolución de Conflictos Identificados

Durante el análisis se identificó y resolvió el siguiente conflicto entre requisitos:

**Conflicto RF-07 vs. RNF-01**

| Elemento | Descripción |
| :--- | :--- |
| **Conflicto** | RF-07 exige que el almacenamiento interno use JSON, mientras que RNF-01 prohíbe exponer ese JSON al usuario. |
| **Impacto potencial** | Una implementación naive podría mostrar el JSON crudo como interfaz de edición, violando RNF-01. |
| **Resolución adoptada** | La GUI debe implementarse como una **barrera de abstracción total**: el JSON es exclusivamente una representación interna de persistencia, invisible e inaccesible para el usuario final a través de la interfaz. El diseño de la arquitectura debe garantizar esta separación. |
| **Estado** | ✅ Resuelto. Sin conflictos remanentes en el conjunto de requisitos. |

---

## ENTREGABLE 5 — Sistemas Habilitadores (Outcome e)

> **Outcome 6.4.3.2.e:** *"Enabling systems or services required for the definition of system requirements are available."*

Los siguientes sistemas habilitadores fueron identificados y confirmados como disponibles para soportar la fase de Definición de Requisitos del Sistema:

| ID | Sistema Habilitador | Propósito en este Proceso | Estado |
| :--- | :--- | :--- | :---: |
| **SH-01** | Repositorio de control de versiones (ej. Git / GitHub) | Gestión y trazabilidad de cambios en los documentos de requisitos y artefactos del proyecto. | ✅ Disponible |
| **SH-02** | Herramienta de modelado y validación JSON Schema | Validación formal de la estructura de datos del archivo `.pro` antes de que sea consumida por el diseño de arquitectura. | ✅ Disponible |
| **SH-03** | Norma ISO/IEC/IEEE 24774 (referencia) | Define los elementos de proceso que el sistema debe soportar y editar. Guía la definición de RF-02, RF-03, RF-04, RF-05. | ✅ Disponible |
| **SH-04** | Norma ISO/IEC/IEEE 12207:2017 (referencia) | Marco normativo que rige la estructura y completitud del presente proceso de definición de requisitos. | ✅ Disponible |
| **SH-05** | Entorno de navegador para pruebas de concepto | Permite validar la factibilidad técnica de los requisitos (ej. generación de PDF en cliente, compatibilidad de APIs del navegador). | ✅ Disponible |

---

## ENTREGABLE 6 — Trazabilidad Bidireccional (Outcome f)

> **Outcome 6.4.3.2.f:** *"Traceability of the system requirements to the stakeholder requirements is developed."*

### 6.1 Trazabilidad Descendente (Stakeholder → Sistema)

*Desde las necesidades de negocio hasta los requisitos del sistema.*

| ID Necesidad | ID Req. Stakeholder | Descripción Stakeholder | Requisitos del Sistema Derivados |
| :--- | :--- | :--- | :--- |
| N1 | REQ-STK-01 | Crear descripción de proceso con nombre del cliente y del proceso. | RF-01, RF-02, RNF-04 |
| N2 | REQ-STK-02 | Plantillas para cargue y descargue de datos estructurados. | RF-03, RF-04, RF-07 |
| N5 | REQ-STK-03 | Ejecución y carga desde URL con parámetros. | RF-05, RNF-05 |
| N4 | REQ-STK-04 | Validación estricta de datos ingresados. | RF-06, RNF-03 |
| N6 | REQ-STK-05 | Exportar descripciones a PDF formalizados. | RF-08, RF-12, RF-13 |
| N3 | REQ-STK-06 | No requerir integraciones externas; disponibilidad 100%. | RNF-01, RNF-02, RST-01 |
| N7 | REQ-STK-07 | Mensajes claros de validación. | RF-09 |
| N8 | REQ-STK-08 | Vista previa para impresión. | RF-10, RF-11 |
| — | REQ-STK-09 | Mantener estructura jerárquica del proceso. | RF-04, RF-05, RF-06, RNF-04 |
| — | REQ-STK-10 | Reorganizar actividades y tareas. | RF-06 |

### 6.2 Trazabilidad Ascendente (Sistema → Stakeholder)

*Desde los requisitos del sistema hacia su origen en los Stakeholders.*

| ID Req. Sistema | Descripción (Resumen) | Req. Stakeholder Origen | Necesidad Raíz |
| :--- | :--- | :--- | :--- |
| RF-01 | Crear nueva descripción de proceso | REQ-STK-01 | N1 |
| RF-02 | Registrar nombre, propósito y resultados | REQ-STK-01 | N1 |
| RF-03 | CRUD de elementos del proceso | REQ-STK-02 | N2 |
| RF-04 | Asociar actividades al proceso | REQ-STK-02, REQ-STK-09 | N2, N8 |
| RF-05 | Asociar tareas a actividades | REQ-STK-03, REQ-STK-09 | N5, N8 |
| RF-06 | Reorganizar actividades y tareas | REQ-STK-04, REQ-STK-10 | N4, N5 |
| RF-07 | Guardar archivo `.pro` (JSON) | REQ-STK-02 | N2 |
| RF-08 | Cargar archivo `.pro` | REQ-STK-05 | N6 |
| RF-09 | Impedir guardado de procesos incompletos + mensajes | REQ-STK-06, REQ-STK-07 | N4, N7 |
| RF-10 | Generar vista previa | REQ-STK-08 | N6 |
| RF-11 | Imprimir | REQ-STK-08 | N6 |
| RF-12 | Exportar a PDF | REQ-STK-05 | N6 |
| RF-13 | Seleccionar orientación de salida | REQ-STK-05 | N6 |
| RNF-01 | Operable sin conocer JSON | REQ-STK-06 | N3, N7 |
| RNF-02 | Compatibilidad Chrome/Edge/Firefox | REQ-STK-06 | N3 |
| RNF-03 | Tiempo de respuesta < 2s *(CPM-01)* | REQ-STK-04 | N4 |
| RNF-04 | Integridad íntegra de datos | REQ-STK-01 | N1 |
| RNF-05 | Portabilidad de archivos `.pro` | REQ-STK-03 | N5 |
| RNF-06 | Facilidad de mantenimiento | *(Necesidad implícita del equipo de desarrollo)* | — |
| RST-01 | Operación 100% en cliente | REQ-STK-06 | N3 |
| RST-02 | Formato JSON para `.pro` | REQ-STK-02 | N2 |
| RST-03 | Abstracción JSON en GUI | REQ-STK-06 | N3, N7 |
| RST-04 | Metodología Cascada / Baseline congelado | *(Restricción del proyecto)* | — |

---

## ENTREGABLE 7 — Verificación de Cumplimiento de Outcomes (Checklist 6.4.3.2)

Como resumen ejecutivo del proceso, se certifica el cumplimiento de todos los resultados esperados (outcomes) de la cláusula **6.4.3.2**:

| Outcome | Descripción | Entregable que lo evidencia | Estado |
| :--- | :--- | :--- | :---: |
| **a** | Descripción del sistema con interfaces, funciones y límites definidos. | Entregable 1 | ✅ Cumplido |
| **b** | Requisitos funcionales, de rendimiento, de proceso, no funcionales y restricciones definidos. | Entregable 2 | ✅ Cumplido |
| **c** | Medidas Críticas de Rendimiento (CPM) definidas. | Entregable 3 | ✅ Cumplido |
| **d** | Requisitos del sistema analizados (corrección, verificabilidad, factibilidad, conflictos). | Entregable 4 | ✅ Cumplido |
| **e** | Sistemas habilitadores para la definición de requisitos disponibles. | Entregable 5 | ✅ Cumplido |
| **f** | Trazabilidad bidireccional de requisitos del sistema hacia requisitos de Stakeholders desarrollada. | Entregable 6 | ✅ Cumplido |

---

## ENTREGABLE 8 — Acuerdo de Línea Base (Baseline Agreement)

### 8.1 Declaración de Congelamiento

El presente documento, en su versión **1.0**, constituye la **Línea Base Formal (Baseline)** del proceso de Definición de Requisitos del Sistema para el proyecto *Editor de Procesos Standalone según ISO/IEC/IEEE 24774*.

A partir de la firma de este acuerdo:

- Ningún requisito podrá ser añadido, modificado o eliminado sin la aprobación formal de todos los Stakeholders identificados mediante un proceso de control de cambios documentado.
- El equipo de diseño y desarrollo podrá proceder a la siguiente fase del modelo Cascada (**6.4.4 Architecture Definition Process**) con base en este documento.
- Toda desviación respecto a los requisitos aquí definidos durante las fases posteriores debe ser registrada y gestionada como un cambio.

### 8.2 Registro de Aprobación

| Stakeholder | Rol | Firma | Fecha |
| :--- | :--- | :--- | :--- |
| La Empresa (Consultora) | Patrocinador del Proyecto | __________________ | __________ |
| Diseñador de Procesos | Usuario Primario | __________________ | __________ |
| Analista / Auditor | Revisor de Cumplimiento | __________________ | __________ |
| Líder de Desarrollo | Responsable Técnico | __________________ | __________ |
| Cliente Final | Receptor de Entregables | __________________ | __________ |

---

*Fin del documento de Entregables del Proceso 6.4.3 — System Requirements Definition Process*
*Norma de referencia: ISO/IEC/IEEE 12207:2017*
