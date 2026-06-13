<script>
  import { processStore } from '../../stores/processStore.js';
</script>

<section class="results-section glass">
  <div class="header">
    <h3>Resultados Esperados <span class="required">*</span></h3>
    <button class="btn btn-outline btn-sm" on:click={() => processStore.addResultado()}>
      + Añadir Resultado
    </button>
  </div>
  
  <p class="desc">Define los resultados tangibles al ejecutar el proceso (mínimo 1).</p>

  <div class="list">
    {#each $processStore.resultados_esperados as resultado, index}
      <div class="item">
        <span class="number">{index + 1}.</span>
        <input 
          type="text" 
          value={resultado}
          on:input={(e) => processStore.updateResultado(index, e.target.value)}
          placeholder="Ej: Documento de arquitectura firmado"
        />
        <button 
          class="btn btn-danger btn-icon" 
          on:click={() => processStore.removeResultado(index)}
          disabled={$processStore.resultados_esperados.length === 1}
          title="Eliminar"
        >
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>
    {/each}
  </div>
</section>

<style>
  .results-section {
    padding: 2rem;
    border-radius: var(--radius);
    margin-bottom: 2rem;
  }

  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
  }

  h3 {
    margin: 0;
    font-size: 1.2rem;
    color: var(--primary-color);
  }

  .desc {
    font-size: 0.85rem;
    margin-bottom: 1.5rem;
  }

  .required {
    color: var(--danger-color);
  }

  .btn-sm {
    padding: 0.4rem 0.8rem;
    font-size: 0.8rem;
  }

  .list {
    display: flex;
    flex-direction: column;
    gap: 1rem;
  }

  .item {
    display: flex;
    align-items: center;
    gap: 1rem;
  }

  .number {
    font-weight: 600;
    color: var(--text-secondary);
    min-width: 20px;
  }

  .btn-icon {
    padding: 0.5rem;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  
  button:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
</style>
