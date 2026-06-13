# Especificación de Requisitos del Sistema (SyRS)
**Proyecto:** Editor de Procesos Standalone según ISO/IEC/IEEE 24774  
**Proceso asociado:** ISO/IEC/IEEE 12207:2017 — Cláusula 6.4.3  
**Metodología de Desarrollo:** Cascada (Waterfall)  
**Versión:** 1.0 — Baseline (Congelado)  
**Estado:** Aprobado  

---

## 1. Introducción y Propósito del Proceso

El proceso **6.4.3: System Requirements Definition** (Definición de Requisitos del Sistema) de la norma ISO/IEC/IEEE 12207:2017 tiene como propósito transformar los requisitos de los stakeholders en una descripción técnica, medible y formal del sistema (el editor standalone de procesos) que detalle sus interfaces, funciones y límites.

Este documento consolida el conjunto completo de entregables exigidos por dicho proceso para el proyecto "Editor de Procesos Standalone", constituyendo la línea base (baseline) de requisitos técnicos del sistema.

### 1.1 Resultados Esperados del Proceso (Outcomes - 6.4.3.2)
Como resultado de la ejecución de este proceso:
- **a)** La descripción del sistema, incluyendo interfaces, funciones y límites, está definida.
- **b)** Los requisitos del sistema (funcionales, rendimiento, proceso, no funcionales) y restricciones están definidos.
- **c)** Las medidas críticas de rendimiento (CPM) están definidas.
- **d)** Los requisitos del sistema han sido analizados para asegurar coherencia y factibilidad.
- **e)** Los sistemas habilitadores/servicios para la definición de requisitos están disponibles.
- **f)** Se establece la trazabilidad bidireccional desde los requisitos del sistema hacia los requerimientos de los stakeholders.

---

## 2. Definición del Límite del Sistema y Contexto (Outcome a)
El sistema es una aplicación aislada (*standalone*). Sus límites y fronteras están contenidos en el entorno de ejecución del navegador web del usuario.

*   **Entradas del sistema:** Archivos físicos locales con extensión `.pro` (JSON formateado) y comandos del usuario mediante ratón y teclado.
*   **Salidas del sistema:** Alteración visual interactiva en la interfaz, descarga de archivos `.pro` en disco local y exportación directa a PDF.
*   **Interfaces de comunicación:** APIs estándar de manipulación del DOM y de persistencia local del navegador. No se contemplan dependencias obligatorias de red (offline-first).

---

## 3. Requisitos del Sistema (Outcome b)

### 3.1 Requisitos Funcionales (RF)
*   **RF-01: Creación de proceso:** Inicializar en la memoria de la aplicación una estructura de proceso vacía conforme a la norma.
*   **RF-02: Registro de metadatos:** Permitir al usuario registrar y editar el nombre del proceso, el propósito principal y la lista de resultados esperados.
*   **RF-03: Gestión de elementos:** Permitir crear, modificar y eliminar actividades y tareas de manera interactiva.
*   **RF-04: Asociación de actividades:** Añadir múltiples actividades de manera jerárquica al cuerpo del proceso.
*   **RF-05: Asociación de tareas:** Añadir una o más tareas estructuradas dentro de cada actividad definida.
*   **RF-06: Reorganización visual:** Permitir la reordenación visual de actividades y de sus tareas internas mediante arrastre o botones de desplazamiento.
*   **RF-07: Guardado en disco:** Serializar el estado actual del proceso a una estructura JSON y descargar el archivo con extensión `.pro` de forma local.
*   **RF-08: Carga desde disco:** Leer un archivo local con extensión `.pro`, interpretar el JSON, validar su conformidad estructural y reconstruir la estructura en pantalla.
*   **RF-09: Control de completitud:** Bloquear el guardado o exportación final del archivo si existen campos obligatorios vacíos (Nombre, Propósito, Resultados Esperados).
*   **RF-10: Vista previa del proceso:** Generar un renderizado en pantalla de la hoja de proceso final optimizada para impresión.
*   **RF-11: Impresión del documento:** Enviar la vista previa al manejador de impresión nativo del sistema operativo.
*   **RF-12: Exportación a PDF:** Generar un archivo PDF y descargarlo directamente desde el cliente.
*   **RF-13: Configuración de orientación:** Permitir al usuario alternar entre orientación vertical y horizontal para la exportación o impresión del PDF.

### 3.2 Requisitos No Funcionales (RNF) y Calidad
*   **RNF-01: Usabilidad:** La interfaz gráfica debe ocultar el formato y la sintaxis JSON. Toda edición y estructuración se realiza con controles interactivos amigables.
*   **RNF-02: Compatibilidad:** Funcionamiento garantizado y uniforme en las últimas versiones estables de Google Chrome, Microsoft Edge y Mozilla Firefox.
*   **RNF-03: Rendimiento:** Tiempo de respuesta visual de la GUI menor a 2 segundos en cualquier operación de edición local.
*   **RNF-04: Conservación de datos:** Integridad y retención total de la información durante el proceso de guardado/descarga y carga de archivos `.pro`.
*   **RNF-05: Portabilidad:** Los archivos `.pro` generados deben ser legibles y editables en cualquier instalación local del software.
*   **RNF-06: Mantenibilidad:** Código modular, estructurado y documentado, permitiendo adición de reglas de validación en el futuro.

---

## 4. Análisis de Requisitos y Medidas Críticas (Outcome c, d)

### 4.1 Medidas Críticas de Rendimiento (CPM)
Se designa formalmente el requisito **RNF-03 (Tiempo de respuesta < 2s)** como una Medida Crítica de Rendimiento. Las decisiones de diseño arquitectónico y de renderizado del frontend (como el uso del framework Svelte sin Virtual DOM) deberán justificar esta métrica mediante optimización y pruebas de rendimiento.

### 4.2 Resolución de Conflictos e Inconsistencias
*   **Conflicto: Portabilidad de archivos locales vs. Seguridad de datos:** El uso de archivos `.pro` locales permite a los usuarios compartir datos de forma transparente (RNF-05) pero traslada la responsabilidad de protección de información al sistema de archivos local.
    *Resolución:* El sistema funcionará en un esquema de confianza y aislamiento completo, sin almacenar información en la nube. El usuario es dueño total de sus archivos locales.

---

## 5. Trazabilidad Bidireccional Requisitos del Sistema ↔ Requisitos de Stakeholders (Outcome f)

Matriz formal que vincula los requisitos funcionales/no funcionales de sistema con los de interesados (StRS).

| Requisito del Sistema (RF/RNF) | Requisito Stakeholder Asociado | Tipo de Cobertura |
| :--- | :--- | :---: |
| **RF-01** (Crear proceso) | REQ-STK-01 | Completa |
| **RF-02** (Registro de metadatos) | REQ-STK-01, REQ-STK-02 | Completa |
| **RF-03** (Modificar/Eliminar elementos) | REQ-STK-05 | Completa |
| **RF-04** (Asociar actividades) | REQ-STK-02, REQ-STK-10 | Completa |
| **RF-05** (Asociar tareas) | REQ-STK-02, REQ-STK-10 | Completa |
| **RF-06** (Reorganizar actividades/tareas) | REQ-STK-05 | Completa |
| **RF-07** (Guardar archivo `.pro`) | REQ-STK-03 | Completa |
| **RF-08** (Cargar archivo `.pro`) | REQ-STK-04 | Completa |
| **RF-09** (Validación de completitud) | REQ-STK-06 | Completa |
| **RF-10** (Vista previa) | REQ-STK-08 | Completa |
| **RF-11** (Impresión) | REQ-STK-08 | Completa |
| **RF-12** (Exportación a PDF) | REQ-STK-09 | Completa |
| **RF-13** (Orientación configurable) | REQ-STK-09 | Completa |
| **RNF-01** (Usabilidad sin JSON) | REQ-STK-07 | Completa |
| **RNF-02** (Compatibilidad navegadores) | REQ-STK-06 (Ausencia integraciones) | Completa |
| **RNF-03** (Tiempo de respuesta < 2s) | REQ-STK-04 (Rendimiento) | Completa |
| **RNF-04** (Conservación íntegra) | REQ-STK-03 (Guardado local) | Completa |
| **RNF-05** (Portabilidad de archivos `.pro`)| REQ-STK-04 (Carga local) | Completa |
| **RNF-06** (Facilidad de mantenimiento) | REQ-STK-10 (Soporte evolutivo) | Completa |

---

## 6. Registro de Habilitadores y Aprobación (Outcome e, f)

### 6.1 Sistemas Habilitadores Disponibles
Se confirma la disponibilidad de las siguientes herramientas de análisis y definición:
- Validador JSON Schema online y local para verificación de payload de pruebas.
- Herramienta de modelado y dibujo de arquitectura para control de fronteras.

### 6.2 Lista de Verificación de Salidas (Checklist 6.4.3.2)
- `[x]` **a)** Descripción del sistema y límites funcionales definidos (Sección 2).
- `[x]` **b)** Requisitos funcionales, no funcionales y de calidad especificados (Sección 3).
- `[x]` **c)** Medidas críticas de rendimiento (CPM) identificadas (Sección 4.1).
- `[x]` **d)** Requisitos analizados para consistencia y factibilidad (Sección 4.2).
- `[x]` **e)** Sistemas habilitadores disponibles y configurados (Sección 6.1).
- `[x]` **f)** Trazabilidad bidireccional establecida en la matriz (Sección 5).

### 6.3 Aprobación de la Línea Base
Este documento queda firmado y aprobado como la versión Baseline v1.0 para el diseño técnico del sistema.

| Rol | Nombre | Fecha de Aprobación |
| :--- | :--- | :--- |
| Responsable de Proyecto | ____________________________ | 13/06/2026 |
| Líder Técnico / Arquitecto | ____________________________ | 13/06/2026 |
| Analista de Requisitos | ____________________________ | 13/06/2026 |
| Evaluador / Auditor | ____________________________ | 13/06/2026 |
