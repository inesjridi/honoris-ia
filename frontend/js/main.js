/**
 * =============================================================================
 * Honoris AI — Script Principal
 * Navigation SPA, état global, utilitaires, initialisation
 * =============================================================================
 */

// ─── État Global de l'Application ───
const AppState = {
  currentPage: 'dashboard',
  serverOnline: false,
};

// ─────────────────────────────────────────────
// NAVIGATION SPA (Single Page Application)
// ─────────────────────────────────────────────

/**
 * Navigue vers une page donnée en affichant/masquant les sections.
 * @param {string} pageId - Identifiant de la page (ex: 'chat', 'dashboard')
 */
function navigateTo(pageId) {
  // Masquer toutes les pages
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));

  // Afficher la page cible
  const targetPage = document.getElementById(`page-${pageId}`);
  if (targetPage) {
    targetPage.classList.add('active');
    AppState.currentPage = pageId;
  }

  // Mettre à jour l'élément actif dans la sidebar
  document.querySelectorAll('.nav-item').forEach(item => {
    item.classList.remove('active');
    if (item.dataset.page === pageId) {
      item.classList.add('active');
    }
  });

  // Actions spéciales lors de l'arrivée sur certaines pages
  if (pageId === 'library') {
    loadLibrary();
  }

  // Fermer la sidebar sur mobile après navigation
  if (window.innerWidth <= 768) {
    closeSidebar();
  }

  // Scroll en haut
  window.scrollTo({ top: 0, behavior: 'smooth' });

  // Réinitialiser les icônes Lucide pour les éléments chargés dynamiquement
  lucide.createIcons();
}

// ─────────────────────────────────────────────
// SIDEBAR (Mobile)
// ─────────────────────────────────────────────

function toggleSidebar() {
  const sidebar = document.getElementById('sidebar');
  sidebar.classList.toggle('open');
}

function closeSidebar() {
  const sidebar = document.getElementById('sidebar');
  sidebar.classList.remove('open');
}

// Fermer la sidebar en cliquant à l'extérieur sur mobile
document.addEventListener('click', (e) => {
  const sidebar = document.getElementById('sidebar');
  const toggle = document.getElementById('sidebarToggle');
  if (
    window.innerWidth <= 768 &&
    sidebar.classList.contains('open') &&
    !sidebar.contains(e.target) &&
    !toggle.contains(e.target)
  ) {
    closeSidebar();
  }
});

// ─────────────────────────────────────────────
// LOADER GLOBAL
// ─────────────────────────────────────────────

function showLoader() {
  document.getElementById('globalLoader').classList.add('visible');
}

function hideLoader() {
  document.getElementById('globalLoader').classList.remove('visible');
}

// ─────────────────────────────────────────────
// TOAST NOTIFICATIONS
// ─────────────────────────────────────────────

/**
 * Affiche une notification toast.
 * @param {string} message - Message à afficher
 * @param {'info'|'success'|'error'} type - Type de notification
 * @param {number} duration - Durée d'affichage en ms
 */
function showToast(message, type = 'info', duration = 4000) {
  const container = document.getElementById('toastContainer');
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.textContent = message;

  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(40px)';
    toast.style.transition = 'all 0.3s ease';
    setTimeout(() => toast.remove(), 300);
  }, duration);
}

// ─────────────────────────────────────────────
// UTILITAIRES DE FORMULAIRES
// ─────────────────────────────────────────────

/**
 * Met à jour le compteur de caractères d'un textarea.
 * @param {string} textareaId - ID du textarea
 * @param {string} counterId - ID de l'élément compteur
 * @param {number} maxLength - Longueur maximale
 */
function updateCharCount(textareaId, counterId, maxLength) {
  const textarea = document.getElementById(textareaId);
  const counter = document.getElementById(counterId);
  if (textarea && counter) {
    const count = textarea.value.length;
    counter.textContent = `${count} / ${maxLength}`;
    counter.style.color = count > maxLength * 0.9 ? 'var(--uc-red)' : '';
  }
}

/**
 * Redimensionne automatiquement un textarea selon son contenu.
 * @param {HTMLTextAreaElement} el - L'élément textarea
 */
function autoResizeTextarea(el) {
  el.style.height = 'auto';
  el.style.height = Math.min(el.scrollHeight, 120) + 'px';
}

/**
 * Désactive/active un bouton avec indicateur de chargement.
 * @param {string} btnId - ID du bouton
 * @param {boolean} loading - État de chargement
 * @param {string} originalText - Texte original du bouton
 */
function setButtonLoading(btnId, loading, originalText = null) {
  const btn = document.getElementById(btnId);
  if (!btn) return;
  btn.disabled = loading;
  if (loading) {
    btn.dataset.originalHtml = btn.innerHTML;
    btn.innerHTML = `
      <svg class="spin-inline" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24"
           fill="none" stroke="currentColor" stroke-width="2">
        <path d="M21 12a9 9 0 1 1-6.219-8.56"/>
      </svg>
      Génération en cours...
    `;
  } else {
    if (btn.dataset.originalHtml) {
      btn.innerHTML = btn.dataset.originalHtml;
      lucide.createIcons();
    }
  }
}

// Style pour spinner inline
const style = document.createElement('style');
style.textContent = '.spin-inline { animation: spin 0.8s linear infinite; }';
document.head.appendChild(style);

// ─────────────────────────────────────────────
// RENDU DE MARKDOWN SIMPLE
// ─────────────────────────────────────────────

/**
 * Convertit du Markdown simple en HTML.
 * Supporte : **gras**, *italique*, • listes, sauts de ligne
 * @param {string} text - Texte Markdown
 * @returns {string} - HTML correspondant
 */
function renderMarkdown(text) {
  if (!text) return '';
  return text
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.+?)\*/g, '<em>$1</em>')
    .replace(/^#{1,3}\s(.+)$/gm, '<strong class="md-heading">$1</strong>')
    .replace(/^•\s(.+)$/gm, '<span class="md-bullet">• $1</span>')
    .replace(/^→\s(.+)$/gm, '<span class="md-arrow">→ $1</span>')
    .replace(/\n/g, '<br>');
}

// ─────────────────────────────────────────────
// VÉRIFICATION DU SERVEUR
// ─────────────────────────────────────────────

async function checkServer() {
  const isOnline = await checkServerHealth();
  AppState.serverOnline = isOnline;
  if (!isOnline) {
    showToast(
      '⚠️ Le serveur backend n\'est pas accessible. Lancez le backend sur le port 8000.',
      'error',
      8000
    );
  }
}

// ─────────────────────────────────────────────
// INITIALISATION
// ─────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', async () => {
  // Vérifier la connectivité du backend
  await checkServer();

  // Initialiser les icônes Lucide
  lucide.createIcons();

  // Afficher le dashboard par défaut
  navigateTo('dashboard');

  console.log(
    '%c🎓 Honoris AI — Supervisor Académique\n%cUniversité Centrale de Tunisie | Honoris United Universities',
    'color: #E30613; font-size: 16px; font-weight: bold;',
    'color: #0B1E33; font-size: 12px;'
  );
});
