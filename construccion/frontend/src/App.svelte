<script>
  import Topbar from './lib/components/Layout/Topbar.svelte';
  import ProcessForm from './lib/components/Editor/ProcessForm.svelte';
  import ResultadosList from './lib/components/Editor/ResultadosList.svelte';
  import ActivityTree from './lib/components/Editor/ActivityTree.svelte';
</script>

<div class="app-container">
  <Topbar />
  
  <main class="main-content">
    <div class="max-w-container">
      <ProcessForm />
      <ResultadosList />
      <ActivityTree />
    </div>
  </main>
</div>

<style>
  .max-w-container {
    max-width: 900px;
    margin: 0 auto;
    padding-bottom: 4rem;
  }
</style>
