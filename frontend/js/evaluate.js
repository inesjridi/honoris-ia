/**
 * =============================================================================
 * Honoris AI — Module Évaluation de PFE
 * Gestion du formulaire et affichage des résultats d'évaluation
 * =============================================================================
 */

/**
 * Soumet le formulaire d'évaluation et affiche les résultats.
 */
async function submitEvaluation() {
  // Récupération des valeurs
  const title       = document.getElementById('evalTitle').value.trim();
  const field       = document.getElementById('evalField').value;
  const description = document.getElementById('evalDescription').value.trim();

  // Validation côté client
  if (!title) {
    showToast('Veuillez saisir le titre de votre projet.', 'error');
    document.getElementById('evalTitle').focus();
    return;
  }
  if (!field) {
    showToast('Veuillez sélectionner votre filière.', 'error');
    return;
  }
  if (description.length < 20) {
    showToast('La description doit comporter au moins 20 caractères.', 'error');
    document.getElementById('evalDescription').focus();
    return;
  }

  // État de chargement
  setButtonLoading('evalBtn', true);
  showLoader();

  const resultsEl = document.getElementById('evalResults');
  resultsEl.innerHTML = `
    <div class="empty-state">
      <div class="loader-spinner" style="width:40px;height:40px;border-width:4px;border-color:var(--border);border-top-color:var(--uc-red);"></div>
      <p style="margin-top:16px;color:var(--text-muted);">Analyse en cours...</p>
    </div>
  `;

  try {
    const data = await apiEvaluate(title, field, description);
    renderEvaluationResult(data, title);
    showToast('Évaluation générée avec succès !', 'success');
  } catch (error) {
    resultsEl.innerHTML = `
      <div class="empty-state">
        <div class="empty-icon"><i data-lucide="alert-circle"></i></div>
        <h3>Erreur de connexion</h3>
        <p>Impossible de contacter le serveur. Vérifiez que le backend est bien lancé.</p>
      </div>
    `;
    showToast('Erreur : ' + error.message, 'error');
    lucide.createIcons();
  } finally {
    setButtonLoading('evalBtn', false);
    hideLoader();
  }
}

/**
 * Affiche les résultats de l'évaluation dans le panneau de résultats.
 * @param {object} data - Données de l'évaluation (EvaluateResponse)
 * @param {string} title - Titre du projet
 */
function renderEvaluationResult(data, title) {
  const resultsEl = document.getElementById('evalResults');

  // Classe de couleur pour le score
  const scoreClass = data.score >= 8 ? 'excellent' :
                     data.score >= 7 ? 'good' :
                     data.score >= 5 ? 'medium' : 'low';

  // Score en étoiles
  const stars = '★'.repeat(Math.round(data.score / 2)) + '☆'.repeat(5 - Math.round(data.score / 2));

  resultsEl.innerHTML = `
    <div class="result-content">
      
      <!-- En-tête avec score -->
      <div class="result-header">
        <div>
          <div class="result-title">${title}</div>
          <div style="font-size:13px;color:var(--text-secondary);margin-top:4px;">${data.field || 'Filière non précisée'}</div>
        </div>
        <div class="score-display">
          <div class="score-circle ${scoreClass}">${data.score}<span style="font-size:14px;">/10</span></div>
          <span class="score-label" style="color:${getScoreColor(data.score)}">${getScoreLabel(data.score)}</span>
        </div>
      </div>

      <!-- Résumé -->
      <div class="result-summary">${renderMarkdown(data.summary)}</div>

      <!-- Points Forts -->
      <div class="result-section">
        <div class="result-section-title green">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="m5 12 5 5L20 7"/></svg>
          Points Forts
        </div>
        <div class="result-list">
          ${data.strengths.map(s => `<div class="result-list-item">${s}</div>`).join('')}
        </div>
      </div>

      <!-- Points Faibles -->
      <div class="result-section">
        <div class="result-section-title red">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M18 6 6 18M6 6l12 12"/></svg>
          Points à Améliorer
        </div>
        <div class="result-list">
          ${data.weaknesses.map(w => `<div class="result-list-item">${w}</div>`).join('')}
        </div>
      </div>

      <!-- Faisabilité -->
      <div class="result-section">
        <div class="result-section-title blue">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>
          Faisabilité
        </div>
        <div class="result-summary" style="border-left-color:var(--info);">${renderMarkdown(data.feasibility)}</div>
      </div>

      <!-- Idée améliorée -->
      <div class="result-section">
        <div class="result-section-title navy">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 2a10 10 0 1 0 10 10"/><path d="M15 2a7 7 0 0 1 7 7"/><path d="M12 6v6l4 2"/></svg>
          Suggestion d'Amélioration
        </div>
        <div class="result-summary" style="border-left-color:var(--uc-navy);">${renderMarkdown(data.improved_idea)}</div>
      </div>

      <!-- Stack Technique -->
      <div class="result-section">
        <div class="result-section-title navy">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="m18 20 3-3-3-3"/><path d="M3 7v3a5 5 0 0 0 5 5h13"/><path d="m6 4-3 3 3 3"/><path d="M21 17v-3a5 5 0 0 0-5-5H3"/></svg>
          Stack Technique Recommandé
        </div>
        <div class="tech-tags">
          ${data.tech_stack.map(t => `<span class="tech-tag">${t}</span>`).join('')}
        </div>
      </div>

      <!-- Planning -->
      <div class="result-section">
        <div class="result-section-title navy">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><rect width="18" height="18" x="3" y="4" rx="2" ry="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/></svg>
          Planning Proposé
        </div>
        <div class="result-list">
          ${data.planning.map(p => `<div class="result-list-item">${p}</div>`).join('')}
        </div>
      </div>

      <!-- Références -->
      <div class="result-section">
        <div class="result-section-title blue">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/></svg>
          Références Bibliographiques
        </div>
        <div class="result-list">
          ${data.references.map(r => `<div class="result-list-item">${r}</div>`).join('')}
        </div>
      </div>

      <!-- Conseils Soutenance -->
      <div class="result-section">
        <div class="result-section-title" style="color:var(--uc-red);">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>
          Conseils pour la Soutenance
        </div>
        <div class="result-list">
          ${data.defense_tips.map(t => `<div class="result-list-item">${t}</div>`).join('')}
        </div>
      </div>

    </div>
  `;

  lucide.createIcons();
}

// ─────────────────────────────────────────────
// UTILITAIRES
// ─────────────────────────────────────────────

function getScoreColor(score) {
  if (score >= 8) return 'var(--success)';
  if (score >= 7) return 'var(--info)';
  if (score >= 5) return 'var(--warning)';
  return 'var(--error)';
}

function getScoreLabel(score) {
  if (score >= 8) return '🏆 Excellent';
  if (score >= 7) return '👍 Très bien';
  if (score >= 6) return '✅ Bien';
  if (score >= 5) return '⚠️ Passable';
  return '❌ À retravailler';
}
