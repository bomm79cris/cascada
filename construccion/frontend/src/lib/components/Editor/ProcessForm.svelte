<script>
  import { processStore } from '../../stores/processStore.js';
</script>

<section class="form-section glass">
  <h3>Metadatos del Proceso</h3>
  
  <div class="input-group">
    <label for="nombre">Nombre del Proceso <span class="required">*</span></label>
    <input 
      type="text" 
      id="nombre" 
      bind:value={$processStore.nombre} 
      placeholder="Ej: Gestión de Requisitos" 
    />
  </div>

  <div class="input-group">
    <label for="autor">Autor / Responsable</label>
    <input 
      type="text" 
      id="autor" 
      bind:value={$processStore.autor} 
      placeholder="Nombre del encargado" 
    />
  </div>

  <div class="input-group">
    <label for="proposito">Propósito <span class="required">*</span></label>
    <textarea 
      id="proposito" 
      bind:value={$processStore.proposito} 
      placeholder="Describe brevemente el objetivo principal del proceso..."
    ></textarea>
  </div>
</section>

<style>
  .form-section {
    padding: 2rem;
    border-radius: var(--radius);
    margin-bottom: 2rem;
  }

  h3 {
    margin-top: 0;
    margin-bottom: 1.5rem;
    font-size: 1.2rem;
    color: var(--primary-color);
  }

  .input-group {
    margin-bottom: 1.5rem;
  }

  .input-group:last-child {
    margin-bottom: 0;
  }

  .required {
    color: var(--danger-color);
  }
</style>
