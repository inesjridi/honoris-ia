/**
 * =============================================================================
 * Honoris AI — Module API
 * Fonctions d'appel à l'API backend (FastAPI)
 * =============================================================================
 */

// URL de base de l'API backend
const API_BASE_URL = 'http://localhost:8000/api';

/**
 * Effectue un appel API générique avec gestion des erreurs.
 * @param {string} endpoint - L'endpoint (ex: '/chat')
 * @param {string} method - Méthode HTTP ('GET', 'POST', etc.)
 * @param {object|null} body - Corps de la requête (JSON)
 * @returns {Promise<object>} - La réponse JSON parsée
 * @throws {Error} En cas d'erreur réseau ou serveur
 */
async function apiCall(endpoint, method = 'GET', body = null) {
  const options = {
    method,
    headers: { 'Content-Type': 'application/json' },
  };

  if (body) {
    options.body = JSON.stringify(body);
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, options);

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.detail || `Erreur serveur : ${response.status}`);
  }

  return response.json();
}

// ─────────────────────────────────────────────
// CHATBOT
// ─────────────────────────────────────────────

/**
 * Envoie un message au chatbot.
 * @param {string} message - Le message de l'étudiant
 * @param {Array} history - Historique de conversation
 * @returns {Promise<{response: string, source: string}>}
 */
async function apiChat(message, history = []) {
  return apiCall('/chat', 'POST', { message, history });
}

// ─────────────────────────────────────────────
// ÉVALUATION
// ─────────────────────────────────────────────

/**
 * Soumet une idée de PFE pour évaluation.
 * @param {string} title - Titre du projet
 * @param {string} field - Filière
 * @param {string} description - Description du projet
 * @returns {Promise<EvaluateResponse>}
 */
async function apiEvaluate(title, field, description) {
  return apiCall('/evaluate', 'POST', { title, field, description });
}

// ─────────────────────────────────────────────
// GUIDE DE PROJET
// ─────────────────────────────────────────────

/**
 * Génère un guide de projet.
 * @param {string} title - Titre du projet
 * @param {string} field - Filière
 * @param {string} duration - Durée (ex: '4 mois')
 * @param {string} methodology - Méthodologie
 * @returns {Promise<GuideResponse>}
 */
async function apiGuide(title, field, duration, methodology) {
  return apiCall('/guide', 'POST', { title, field, duration, methodology });
}

// ─────────────────────────────────────────────
// COACH SOUTENANCE
// ─────────────────────────────────────────────

/**
 * Génère un plan de soutenance.
 * @param {string} title - Titre du PFE
 * @param {string} duration - Durée de soutenance
 * @param {string} field - Filière (optionnel)
 * @returns {Promise<PresentationResponse>}
 */
async function apiPresentation(title, duration, field = null) {
  return apiCall('/presentation', 'POST', { title, duration, field });
}

// ─────────────────────────────────────────────
// BIBLIOTHÈQUE PFE
// ─────────────────────────────────────────────

/**
 * Récupère la liste des PFE archivés.
 * @param {string} field - Filière pour filtrer (optionnel)
 * @param {string} search - Terme de recherche (optionnel)
 * @returns {Promise<LibraryResponse>}
 */
async function apiGetPFE(field = '', search = '') {
  let endpoint = '/pfe';
  const params = new URLSearchParams();
  if (field) params.append('field', field);
  if (search) params.append('search', search);
  if (params.toString()) endpoint += `?${params.toString()}`;
  return apiCall(endpoint, 'GET');
}

/**
 * Récupère le détail d'un PFE par son ID.
 * @param {number} id - ID du PFE
 * @returns {Promise<PFEProject>}
 */
async function apiGetPFEDetail(id) {
  return apiCall(`/pfe/${id}`, 'GET');
}

// ─────────────────────────────────────────────
// SANTÉ DU SERVEUR
// ─────────────────────────────────────────────

/**
 * Vérifie que le backend est disponible.
 * @returns {Promise<boolean>}
 */
async function checkServerHealth() {
  try {
    await apiCall('/health', 'GET'); // appel à /api/health
    return true;
  } catch {
    try {
      // Essai fallback sur la racine
      const r = await fetch('http://localhost:8000/');
      return r.ok;
    } catch {
      return false;
    }
  }
}
