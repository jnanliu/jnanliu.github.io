document.querySelectorAll('.bibtex-toggle').forEach((button) => {
  button.addEventListener('click', () => {
    const panel = document.getElementById(button.getAttribute('aria-controls'));
    const isOpen = button.getAttribute('aria-expanded') === 'true';
    button.setAttribute('aria-expanded', String(!isOpen));
    panel.hidden = isOpen;
  });
});

function selectCitation(code) {
  const range = document.createRange();
  range.selectNodeContents(code);
  const selection = window.getSelection();
  selection.removeAllRanges();
  selection.addRange(range);
}

document.querySelectorAll('.bibtex-copy').forEach((button) => {
  button.addEventListener('click', async () => {
    const panel = button.closest('.bibtex-panel');
    const code = panel.querySelector('code');
    const status = panel.querySelector('.bibtex-status');
    let copied = false;
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(code.textContent);
        copied = true;
      } catch (_) {
        // Local-file previews and browser permissions may need a fallback.
      }
    }
    if (!copied) {
      selectCitation(code);
      try {
        copied = document.execCommand('copy');
      } catch (_) {
        copied = false;
      }
      if (copied) window.getSelection().removeAllRanges();
    }
    status.textContent = copied ? 'Copied!' : 'Text selected. Press ⌘C or Ctrl+C.';
  });
});
