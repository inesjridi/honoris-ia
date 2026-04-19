/**
 * =============================================================================
 * Honoris AI — Module Guide de Projet
 * Formulaire et rendu du guide de projet personnalisé
 * =============================================================================
 */

async function submitGuide() {
  const title       = document.getElementById('guideTitle').value.trim();
  const field       = document.getElementById('guideField').value;
  const duration    = document.getElementById('guideDuration').value;
  const methodology = document.getElementById('guideMethodology').value;

  if (!title) {
    showToast('Veuillez saisir le titre de votre projet.', 'error');
    document.getElementById('guideTitle').focus();
    return;
  }
  if (!field) {
    showToast('Veuillez sélectionner votre filière.', 'error');
    return;
  }

  setButtonLoading('guideBtn', true);
  showLoader();

  const resultsEl = document.getElementById('guideResults');
  resultsEl.innerHTML = `
    <div class="empty-state">
      <div class="loader-spinner" style="width:40px;height:40px;border-width:4px;border-color:var(--border);border-top-color:var(--uc-red);"></div>
      <p style="margin-top:16px;color:var(--text-muted);">Génération du guide en cours...</p>
    </div>
  `;

  try {
    const data = await apiGuide(title, field, duration, methodology);
    renderGuideResult(data);
    showToast('Guide généré avec succès !', 'success');
  } catch (error) {
    resultsEl.innerHTML = `
      <div class="empty-state">
        <div class="empty-icon"><i data-lucide="alert-circle"></i></div>
        <h3>Erreur de connexion</h3>
        <p>Vérifiez que le backend est bien démarré sur le port 8000.</p>
      </div>
    `;
    showToast('Erreur : ' + error.message, 'error');
    lucide.createIcons();
  } finally {
    setButtonLoading('guideBtn', false);
    hideLoader();
  }
}

function renderGuideResult(data) {
  const resultsEl = document.getElementById('guideResults');

  const phasesHTML = data.phases.map(phase => `
    <div class="phase-card">
      <div class="phase-header">
        <span class="phase-label">${phase.week_or_phase}</span>
        <span class="phase-deliverable">📦 ${phase.deliverable}</span>
      </div>
      <div class="phase-objective">${phase.objective}</div>
      <ul class="phase-tasks">
        ${phase.tasks.map(t => `<li>${t}</li>`).join('')}
      </ul>
    </div>
  `).join('');

  const tipsHTML = data.general_tips.map(t => `<div class="result-list-item">${t}</div>`).join('');

  resultsEl.innerHTML = `
    <div class="result-content">
      
      <div class="result-header">
        <div>
          <div class="result-title">${data.title}</div>
          <div style="margin-top:6px;display:flex;gap:10px;flex-wrap:wrap;">
            <span class="tech-tag">${data.methodology}</span>
            <span class="tech-tag" style="background:var(--uc-red);">${data.total_duration}</span>
          </div>
        </div>
        <div style="font-size:28px;">🗺️</div>
      </div>

      <!-- Phases du projet -->
      <div class="result-section">
        <div class="result-section-title navy">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 22V8"/><path d="m5 12-2-2 7-7 7 7-2 2"/><path d="M5 12H2v10h20V12h-3"/></svg>
          Phases du Projet — Planning Détaillé
        </div>
        ${phasesHTML}
      </div>

      <!-- Conseils généraux -->
      <div class="result-section" style="margin-top:24px;padding-top:20px;border-top:1px solid var(--border);">
        <div class="result-section-title" style="color:var(--uc-red);">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 2a8 8 0 0 1 8 8c0 4.5-5 11-8 13C9 21 4 14.5 4 10a8 8 0 0 1 8-8Z"/><circle cx="12" cy="10" r="1"/></svg>
          Conseils pour la Méthodologie ${data.methodology}
        </div>
        <div class="result-list">${tipsHTML}</div>
      </div>

    </div>
  `;

  lucide.createIcons();
}
