/**
 * =============================================================================
 * Honoris AI — Module Coach Soutenance
 * Formulaire et rendu du plan de soutenance
 * =============================================================================
 */

async function submitPresentation() {
  const title    = document.getElementById('presTitle').value.trim();
  const duration = document.getElementById('presDuration').value;
  const field    = document.getElementById('presField').value || null;

  if (!title) {
    showToast('Veuillez saisir le titre de votre PFE.', 'error');
    document.getElementById('presTitle').focus();
    return;
  }

  setButtonLoading('presBtn', true);
  showLoader();

  const resultsEl = document.getElementById('presResults');
  resultsEl.innerHTML = `
    <div class="empty-state">
      <div class="loader-spinner" style="width:40px;height:40px;border-width:4px;border-color:var(--border);border-top-color:var(--uc-red);"></div>
      <p style="margin-top:16px;color:var(--text-muted);">Préparation de votre soutenance...</p>
    </div>
  `;

  try {
    const data = await apiPresentation(title, duration, field);
    renderPresentationResult(data);
    showToast('Plan de soutenance généré !', 'success');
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
    setButtonLoading('presBtn', false);
    hideLoader();
  }
}

function renderPresentationResult(data) {
  const resultsEl = document.getElementById('presResults');

  // Tabs pour la navigation entre les sections
  resultsEl.innerHTML = `
    <div class="result-content">

      <div class="result-header">
        <div>
          <div class="result-title">${data.title}</div>
          <div style="margin-top:6px;display:flex;gap:10px;flex-wrap:wrap;">
            <span class="tech-tag">${data.total_slides} slides</span>
            <span class="tech-tag" style="background:var(--uc-red);">Soutenance</span>
          </div>
        </div>
        <div style="font-size:28px;">🎤</div>
      </div>

      <!-- Onglets de navigation -->
      <div class="pres-tabs" style="display:flex;gap:6px;margin-bottom:20px;flex-wrap:wrap;">
        <button class="pres-tab active" onclick="showPresTab('slides', this)">📊 Plan de Slides</button>
        <button class="pres-tab" onclick="showPresTab('script', this)">📜 Script</button>
        <button class="pres-tab" onclick="showPresTab('posture', this)">🎯 Posture & Conseils</button>
      </div>

      <!-- Section : Slides -->
      <div id="pres-slides" class="pres-section">
        ${data.slides.map(slide => `
          <div class="slide-card">
            <div class="slide-number">${slide.number}</div>
            <div class="slide-title">${slide.title}</div>
            <ul class="slide-content">
              ${slide.content.filter(c => c.trim()).map(c => `<li>${c}</li>`).join('')}
            </ul>
            <div class="slide-notes">💬 Notes : ${slide.speaker_notes}</div>
          </div>
        `).join('')}
      </div>

      <!-- Section : Script -->
      <div id="pres-script" class="pres-section" style="display:none;">
        <div class="result-section-title navy" style="margin-bottom:12px;">
          Script de Discours — Guide de Présentation
        </div>
        <div class="speech-script">${escapeHtml(data.speech_script)}</div>
        <button class="btn btn-outline" style="margin-top:12px;" onclick="copyScript()">
          <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/></svg>
          Copier le script
        </button>
      </div>

      <!-- Section : Posture & Conseils -->
      <div id="pres-posture" class="pres-section" style="display:none;">
        
        <div class="result-section" style="margin-bottom:24px;">
          <div class="result-section-title navy">🎯 Conseils de Posture & Communication</div>
          <div class="result-list">
            ${data.posture_tips.map(t => `<div class="result-list-item">${renderMarkdown(t)}</div>`).join('')}
          </div>
        </div>

        <div class="result-section">
          <div class="result-section-title" style="color:var(--uc-red);">⚡ Conseils Généraux</div>
          <div class="result-list">
            ${data.general_advice.map(a => `<div class="result-list-item">${a}</div>`).join('')}
          </div>
        </div>

      </div>

    </div>
  `;

  // Styles pour les onglets
  const tabStyle = document.createElement('style');
  tabStyle.textContent = `
    .pres-tab {
      padding: 7px 16px;
      border-radius: 8px;
      border: 1.5px solid var(--border);
      background: var(--bg-base);
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.2s;
    }
    .pres-tab:hover { border-color: var(--uc-red); color: var(--uc-red); }
    .pres-tab.active { background: var(--uc-red); border-color: var(--uc-red); color: white; }
  `;
  if (!document.getElementById('pres-tab-style')) {
    tabStyle.id = 'pres-tab-style';
    document.head.appendChild(tabStyle);
  }

  lucide.createIcons();
}

/**
 * Bascule entre les onglets de la soutenance.
 */
function showPresTab(tabId, btn) {
  document.querySelectorAll('.pres-section').forEach(s => s.style.display = 'none');
  document.querySelectorAll('.pres-tab').forEach(b => b.classList.remove('active'));
  document.getElementById(`pres-${tabId}`).style.display = '';
  btn.classList.add('active');
}

/**
 * Copie le script dans le presse-papier.
 */
async function copyScript() {
  const scriptEl = document.querySelector('.speech-script');
  if (!scriptEl) return;
  try {
    await navigator.clipboard.writeText(scriptEl.textContent);
    showToast('Script copié dans le presse-papier !', 'success', 2000);
  } catch {
    showToast('Impossible de copier automatiquement. Sélectionnez le texte manuellement.', 'error');
  }
}

/**
 * Échappe les caractères HTML spéciaux pour l'affichage du script.
 */
function escapeHtml(text) {
  return text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/\n/g, '\n');
}
