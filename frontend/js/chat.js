/**
 * =============================================================================
 * Honoris AI — Module Chat
 * Gestion de l'interface de chat avec Prof. Honoris
 * =============================================================================
 */

// Historique de conversation (envoyé au backend à chaque requête)
let chatHistory = [];

// ─────────────────────────────────────────────
// ENVOI DE MESSAGES
// ─────────────────────────────────────────────

/**
 * Envoie le message saisi dans l'input et affiche la réponse.
 */
async function sendMessage() {
  const input = document.getElementById('chatInput');
  const message = input.value.trim();

  if (!message) return;

  // Masquer les suggestions après le premier message
  const suggestionsEl = document.getElementById('chatSuggestions');
  if (suggestionsEl) suggestionsEl.style.display = 'none';

  // Afficher le message de l'utilisateur
  appendMessage('user', message);

  // Ajouter au contexte d'historique
  chatHistory.push({ role: 'user', content: message });

  // Vider et désactiver l'input
  input.value = '';
  input.style.height = 'auto';
  setButtonLoading('sendBtn', true);
  document.getElementById('sendBtn').disabled = true;

  // Afficher l'indicateur "en train d'écrire..."
  const typingId = showTypingIndicator();

  try {
    // Appel à l'API backend
    const response = await apiChat(message, chatHistory);

    // Supprimer l'indicateur de frappe
    removeTypingIndicator(typingId);

    // Afficher la réponse
    appendMessage('assistant', response.response, response.source);

    // Ajouter la réponse à l'historique
    chatHistory.push({ role: 'assistant', content: response.response });

    // Limiter l'historique à 20 messages (10 échanges)
    if (chatHistory.length > 20) {
      chatHistory = chatHistory.slice(-20);
    }

  } catch (error) {
    removeTypingIndicator(typingId);
    appendMessage(
      'assistant',
      '❌ Erreur de connexion au serveur. Vérifiez que le backend est bien lancé sur le port 8000.\n\n' +
      'Pour démarrer le backend : `uvicorn app.main:app --reload --port 8000`',
      'error'
    );
    showToast('Impossible de contacter le serveur.', 'error');
    console.error('Erreur chat:', error);
  } finally {
    const btn = document.getElementById('sendBtn');
    if (btn) {
      btn.disabled = false;
      btn.innerHTML = '<i data-lucide="send"></i>';
      lucide.createIcons();
    }
  }
}

/**
 * Envoie un message depuis une suggestion rapide.
 * @param {string} text - Texte de la suggestion
 */
function sendSuggestion(text) {
  const input = document.getElementById('chatInput');
  input.value = text;
  sendMessage();
}

// ─────────────────────────────────────────────
// RENDU DES MESSAGES
// ─────────────────────────────────────────────

/**
 * Ajoute un message dans la zone de chat.
 * @param {'user'|'assistant'} role - Rôle du message
 * @param {string} content - Contenu du message
 * @param {string} source - Source de la réponse ('knowledge_base', 'ia', 'error')
 */
function appendMessage(role, content, source = null) {
  const container = document.getElementById('chatMessages');
  const messageEl = document.createElement('div');
  messageEl.className = `message ${role}-message`;

  const now = new Date();
  const timeStr = now.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });

  // Icône de l'avatar selon le rôle
  const avatarIcon = role === 'assistant' ? 'graduation-cap' : 'user';

  // Badge source (uniquement pour l'IA)
  let sourceBadge = '';
  if (role === 'assistant' && source) {
    const sourceLabel = source === 'knowledge_base' ? '📚 Base de connaissances' :
                        source === 'ia'             ? '🤖 DialoGPT'             :
                        source === 'fallback'       ? '💬 Réponse guidée'       : '';
    if (sourceLabel) {
      sourceBadge = `<span style="font-size:11px; color:var(--text-muted); margin-top:4px; display:block;">${sourceLabel}</span>`;
    }
  }

  // Rendu du contenu avec Markdown simple
  const renderedContent = renderMarkdown(content);

  messageEl.innerHTML = `
    <div class="message-avatar">
      <i data-lucide="${avatarIcon}"></i>
    </div>
    <div class="message-content">
      <div class="message-bubble">${renderedContent}</div>
      ${sourceBadge}
      <span class="message-time">${timeStr}</span>
    </div>
  `;

  container.appendChild(messageEl);

  // Scroll automatique vers le bas
  container.scrollTop = container.scrollHeight;

  // Réinitialiser les icônes Lucide
  lucide.createIcons();
}

// ─────────────────────────────────────────────
// INDICATEUR DE FRAPPE
// ─────────────────────────────────────────────

/**
 * Affiche un indicateur "Prof. Honoris est en train d'écrire...".
 * @returns {string} - ID unique de l'indicateur (pour le supprimer)
 */
function showTypingIndicator() {
  const id = `typing-${Date.now()}`;
  const container = document.getElementById('chatMessages');
  const el = document.createElement('div');
  el.id = id;
  el.className = 'message assistant-message typing-indicator';
  el.innerHTML = `
    <div class="message-avatar">
      <i data-lucide="graduation-cap"></i>
    </div>
    <div class="message-content">
      <div class="message-bubble">
        <div class="typing-dots">
          <span></span><span></span><span></span>
        </div>
      </div>
      <span class="message-time">Prof. Honoris réfléchit...</span>
    </div>
  `;
  container.appendChild(el);
  container.scrollTop = container.scrollHeight;
  lucide.createIcons();
  return id;
}

/**
 * Supprime l'indicateur de frappe.
 * @param {string} id - ID de l'indicateur
 */
function removeTypingIndicator(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

// ─────────────────────────────────────────────
// GESTION DU CLAVIER
// ─────────────────────────────────────────────

/**
 * Gère la touche Entrée pour envoyer le message.
 * Shift+Entrée pour un saut de ligne.
 * @param {KeyboardEvent} event
 */
function handleChatKeydown(event) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
}

// ─────────────────────────────────────────────
// EFFACEMENT DE LA CONVERSATION
// ─────────────────────────────────────────────

/**
 * Efface l'historique et réinitialise le chat.
 */
function clearChat() {
  chatHistory = [];

  const container = document.getElementById('chatMessages');
  container.innerHTML = `
    <div class="message assistant-message">
      <div class="message-avatar">
        <i data-lucide="graduation-cap"></i>
      </div>
      <div class="message-content">
        <div class="message-bubble">
          <strong>Prof. Honoris</strong> — Conversation réinitialisée. Comment puis-je vous aider ? 🎓
        </div>
        <span class="message-time">Maintenant</span>
      </div>
    </div>
  `;

  // Réafficher les suggestions
  const suggestionsEl = document.getElementById('chatSuggestions');
  if (suggestionsEl) suggestionsEl.style.display = '';

  lucide.createIcons();
  showToast('Conversation effacée.', 'success', 2000);
}
