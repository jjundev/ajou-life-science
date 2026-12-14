// The shared review renderer owns grading and locking. Restore only after it mounts.
document.addEventListener('DOMContentLoaded', () => {
  const model = JSON.parse(document.getElementById('review-interaction-model').textContent);
  const {storageKey, readAttempt, writeAttempt} = window.ReviewInteraction;
  const store = window.__odTabStorage;
  let restoring = true;
  document.addEventListener('od:answer', ({detail}) => {
    const card = model.cards[detail.id];
    if (card?.format !== 'short') return;
    // Preserve a manually cleared progress mark when replaying a checked answer.
    if (restoring) {
      detail.restored = true;
      return;
    }
    const key = storageKey(model.documentId, detail.id);
    writeAttempt(store, key, card, detail.selected);
    store.removeItem(key + ':draft');
  }, true);

  for (const [id, card] of Object.entries(model.cards)) {
    if (card.format !== 'short') continue;
    const node = document.getElementById(id);
    const field = node.querySelector('input[type=text]');
    const key = storageKey(model.documentId, id);
    const checked = readAttempt(store, key, card);
    field.value = checked ?? readAttempt(store, key + ':draft', card) ?? '';
    if (checked !== null) node.querySelector('.check-answer').click();
    field.addEventListener('input', () => writeAttempt(store, key + ':draft', card, field.value || null));
  }
  restoring = false;
});
