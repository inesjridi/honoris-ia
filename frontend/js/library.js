/**
 * =============================================================================
 * Honoris AI — Module Bibliothèque PFE
 * Chargement, filtrage et affichage des projets archivés
 * =============================================================================
 */

// État local de la bibliothèque
const LibraryState = {
  allProjects: [],
  currentField: '',
  currentSearch: '',
  loaded: false,
};

/**
 * Charge et affiche la bibliothèque de PFE.
 * Appelé automatiquement à l'arrivée sur la page.
 */
async function loadLibrary() {
  if (LibraryState.loaded) {
    renderLibrary(LibraryState.allProjects, LibraryState.currentField, LibraryState.currentSearch);
    return;
  }

  try {
    const data = await apiGetPFE();
    LibraryState.allProjects = data.projects;
    LibraryState.loaded = true;

    // Générer les boutons de filtre par filière
    renderFieldFilters(data.fields);

    // Afficher tous les projets
    renderLibrary(data.projects, '', '');

  } catch (error) {
    document.getElementById('libraryGrid').innerHTML = `
      <div style="grid-column:1/-1;text-align:center;padding:60px 20px;color:var(--text-muted);">
        <p style="font-size:32px;margin-bottom:16px;">⚠️</p>
        <p style="font-weight:600;color:var(--text-primary);margin-bottom:8px;">Impossible de charger la bibliothèque</p>
        <p style="font-size:14px;">Vérifiez que le backend est bien démarré sur le port 8000.</p>
      </div>
    `;
    document.getElementById('libraryCount').textContent = '';
    showToast('Erreur de chargement de la bibliothèque.', 'error');
  }
}

/**
 * Génère les boutons de filtre par filière dans la barre de filtres.
 * @param {string[]} fields - Liste des filières disponibles
 */
function renderFieldFilters(fields) {
  const container = document.getElementById('fieldFilters');
  const allBtn = container.querySelector('[data-field=""]');

  fields.forEach(field => {
    if (container.querySelector(`[data-field="${field}"]`)) return;
    const btn = document.createElement('button');
    btn.className = 'filter-chip';
    btn.dataset.field = field;
    btn.textContent = field;
    btn.onclick = () => setFieldFilter(btn, field);
    container.appendChild(btn);
  });
}

/**
 * Filtre la bibliothèque selon la filière sélectionnée.
 * @param {HTMLElement} btn - Le bouton cliqué
 * @param {string} field - La filière ('' pour toutes)
 */
function setFieldFilter(btn, field) {
  LibraryState.currentField = field;

  // Mettre à jour l'état actif des boutons
  document.querySelectorAll('.filter-chip').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  // Filtrer et afficher
  const filtered = filterProjects(LibraryState.allProjects, field, LibraryState.currentSearch);
  renderLibrary(filtered, field, LibraryState.currentSearch);
}

/**
 * Filtre la bibliothèque lors d'une saisie dans la barre de recherche.
 */
function filterLibrary() {
  const search = document.getElementById('librarySearch').value.toLowerCase().trim();
  LibraryState.currentSearch = search;

  const filtered = filterProjects(LibraryState.allProjects, LibraryState.currentField, search);
  renderLibrary(filtered, LibraryState.currentField, search);
}

/**
 * Filtre les projets selon la filière et le terme de recherche.
 * @param {object[]} projects - Tous les projets
 * @param {string} field - Filière ('' pour toutes)
 * @param {string} search - Terme de recherche
 * @returns {object[]} - Projets filtrés
 */
function filterProjects(projects, field, search) {
  return projects.filter(p => {
    const matchField = !field || p.field.toLowerCase().includes(field.toLowerCase());
    const matchSearch = !search || (
      p.title.toLowerCase().includes(search) ||
      p.abstract.toLowerCase().includes(search) ||
      p.student.toLowerCase().includes(search) ||
      (p.keywords || []).some(k => k.toLowerCase().includes(search)) ||
      (p.tech_stack || []).some(t => t.toLowerCase().includes(search))
    );
    return matchField && matchSearch;
  });
}

/**
 * Rend la grille de projets PFE.
 * @param {object[]} projects - Projets à afficher
 * @param {string} field - Filière active
 * @param {string} search - Recherche active
 */
function renderLibrary(projects, field, search) {
  const grid = document.getElementById('libraryGrid');
  const count = document.getElementById('libraryCount');

  // Compteur
  const filterInfo = field ? ` en ${field}` : '';
  const searchInfo = search ? ` pour "${search}"` : '';
  count.textContent = `${projects.length} projet${projects.length !== 1 ? 's' : ''}${filterInfo}${searchInfo} trouvé${projects.length !== 1 ? 's' : ''}`;

  if (projects.length === 0) {
    grid.innerHTML = `
      <div style="grid-column:1/-1;text-align:center;padding:60px 20px;color:var(--text-muted);">
        <p style="font-size:32px;margin-bottom:12px;">🔍</p>
        <p style="font-weight:600;color:var(--text-primary);margin-bottom:6px;">Aucun projet trouvé</p>
        <p style="font-size:14px;">Essayez de modifier vos critères de recherche.</p>
      </div>
    `;
    return;
  }

  grid.innerHTML = projects.map(project => renderProjectCard(project)).join('');
  lucide.createIcons();
}

/**
 * Génère le HTML d'une carte de projet PFE.
 * @param {object} project - Données du projet
 * @returns {string} - HTML de la carte
 */
function renderProjectCard(project) {
  // Couleur du badge selon la filière
  const fieldClass = project.field.includes('Informatique') ? 'Informatique' :
                     project.field.includes('Finance')      ? 'Finance' :
                     project.field.includes('Gestion')      ? 'Gestion' : 'default';

  // Note si disponible
  const gradeHTML = project.grade
    ? `<span class="pfe-grade">🏆 ${project.grade}</span>`
    : '';

  // Mots-clés (max 4)
  const keywordsHTML = (project.keywords || []).slice(0, 4)
    .map(kw => `<span class="pfe-keyword">${kw}</span>`)
    .join('');

  return `
    <div class="pfe-card" onclick="showPFEDetail(${project.id})">
      <div class="pfe-card-header">
        <span class="pfe-field-badge ${fieldClass}">${project.field}</span>
        <div style="display:flex;align-items:center;gap:8px;">
          ${gradeHTML}
          <span class="pfe-year">${project.year}</span>
        </div>
      </div>
      <div class="pfe-title">${project.title}</div>
      <div class="pfe-student">
        <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
        ${project.student}
      </div>
      <div class="pfe-abstract">${project.abstract}</div>
      <div class="pfe-keywords">${keywordsHTML}</div>
    </div>
  `;
}

/**
 * Affiche le modal de détail d'un projet PFE.
 * @param {number} id - ID du projet
 */
function showPFEDetail(id) {
  const project = LibraryState.allProjects.find(p => p.id === id);
  if (!project) return;

  const modal = document.getElementById('pfeModal');
  const content = document.getElementById('pfeModalContent');

  const techStackHTML = (project.tech_stack || [])
    .map(t => `<span class="tech-tag">${t}</span>`)
    .join('');

  const keywordsHTML = (project.keywords || [])
    .map(k => `<span class="pfe-keyword" style="font-size:12px;">${k}</span>`)
    .join('');

  const fieldClass = project.field.includes('Informatique') ? 'Informatique' :
                     project.field.includes('Finance')      ? 'Finance' :
                     project.field.includes('Gestion')      ? 'Gestion' : 'default';

  content.innerHTML = `
    <!-- En-tête du modal -->
    <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:20px;gap:12px;">
      <div>
        <div style="display:flex;align-items:center;gap:10px;margin-bottom:10px;flex-wrap:wrap;">
          <span class="pfe-field-badge ${fieldClass}">${project.field}</span>
          <span style="font-size:13px;color:var(--text-muted);">${project.year}</span>
          ${project.grade ? `<span class="pfe-grade">🏆 ${project.grade}</span>` : ''}
        </div>
        <h2 style="font-size:20px;font-weight:700;color:var(--uc-navy);line-height:1.3;">${project.title}</h2>
      </div>
      <button onclick="closePFEModal()" style="width:36px;height:36px;border-radius:50%;border:1.5px solid var(--border);background:var(--bg-base);cursor:pointer;display:flex;align-items:center;justify-content:center;flex-shrink:0;">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M18 6 6 18M6 6l12 12"/></svg>
      </button>
    </div>

    <!-- Infos auteur -->
    <div style="background:var(--bg-base);border-radius:var(--radius-sm);padding:14px;margin-bottom:20px;display:grid;grid-template-columns:1fr 1fr;gap:12px;">
      <div>
        <span style="font-size:11px;color:var(--text-muted);text-transform:uppercase;font-weight:600;">Étudiant</span>
        <p style="font-size:14px;font-weight:600;color:var(--text-primary);margin-top:2px;">${project.student}</p>
      </div>
      <div>
        <span style="font-size:11px;color:var(--text-muted);text-transform:uppercase;font-weight:600;">Encadrant</span>
        <p style="font-size:14px;font-weight:600;color:var(--text-primary);margin-top:2px;">${project.supervisor}</p>
      </div>
    </div>

    <!-- Résumé -->
    <div style="margin-bottom:20px;">
      <div class="result-section-title navy" style="font-size:13px;font-weight:700;margin-bottom:8px;">📄 Résumé</div>
      <p style="font-size:14px;color:var(--text-secondary);line-height:1.7;">${project.abstract}</p>
    </div>

    <!-- Mots-clés -->
    ${keywordsHTML ? `
    <div style="margin-bottom:20px;">
      <div class="result-section-title navy" style="font-size:13px;font-weight:700;margin-bottom:8px;">🏷️ Mots-clés</div>
      <div class="pfe-keywords">${keywordsHTML}</div>
    </div>
    ` : ''}

    <!-- Stack technique -->
    ${techStackHTML ? `
    <div style="margin-bottom:24px;">
      <div class="result-section-title navy" style="font-size:13px;font-weight:700;margin-bottom:8px;">🛠️ Technologies Utilisées</div>
      <div class="tech-tags">${techStackHTML}</div>
    </div>
    ` : ''}

    <!-- Action -->
    <div style="border-top:1px solid var(--border);padding-top:16px;display:flex;justify-content:flex-end;">
      <button class="btn btn-primary" onclick="useAsInspiration('${project.title.replace(/'/g, "\\'")}')">
        <svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>
        Utiliser comme inspiration
      </button>
    </div>
  `;

  modal.classList.add('open');
}

/**
 * Ferme le modal de détail PFE.
 * @param {Event} [e] - L'événement de clic (optionnel)
 */
function closePFEModal(e) {
  const modal = document.getElementById('pfeModal');
  // Fermer uniquement si on clique sur l'overlay (pas sur le contenu)
  if (!e || e.target === modal) {
    modal.classList.remove('open');
  }
}

/**
 * Navigue vers la page d'évaluation en pré-remplissant le titre
 * avec le projet sélectionné comme inspiration.
 * @param {string} title - Titre du projet d'inspiration
 */
function useAsInspiration(title) {
  closePFEModal();
  navigateTo('evaluate');
  setTimeout(() => {
    const titleInput = document.getElementById('evalTitle');
    if (titleInput) {
      titleInput.value = `[Inspiré de] ${title}`;
      titleInput.focus();
    }
    showToast('Titre pré-rempli ! Adaptez votre idée et soumettez l\'évaluation.', 'success');
  }, 300);
}

// Fermer le modal avec la touche Escape
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') closePFEModal({target: document.getElementById('pfeModal')});
});
