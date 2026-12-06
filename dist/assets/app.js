const menuToggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('#main-nav');
function closeMenu() {
  nav.classList.remove('is-open');
  menuToggle.setAttribute('aria-expanded', 'false');
  menuToggle.setAttribute('aria-label', 'Menü megnyitása');
}
menuToggle.addEventListener('click', () => {
  const open = menuToggle.getAttribute('aria-expanded') !== 'true';
  nav.classList.toggle('is-open', open);
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.setAttribute('aria-label', open ? 'Menü bezárása' : 'Menü megnyitása');
});
nav.querySelectorAll('a,button').forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') closeMenu();
});

document.querySelectorAll('button[data-face]').forEach(button => {
  button.addEventListener('click', () => {
    const front = button.dataset.face === 'front';
    document.querySelector('#hero-front').hidden = !front;
    document.querySelector('#hero-back').hidden = front;
    document.querySelectorAll('button[data-face]').forEach(control => {
      const selected = control === button;
      control.classList.toggle('selected', selected);
      control.setAttribute('aria-pressed', String(selected));
    });
  });
});

const quoteDialog = document.querySelector('#quote-dialog');
const privacyDialog = document.querySelector('#privacy-dialog');
const quoteQuantity = document.querySelector('#quote-quantity');
const dialogTriggers = new WeakMap();
const allDialogs = [quoteDialog, privacyDialog];
function syncDialogScroll() {document.body.style.overflow = allDialogs.some(dialog => dialog.open) ? 'hidden' : '';}
function openDialog(dialog, trigger) {
  if (dialog.open) return;
  dialogTriggers.set(dialog, trigger);
  dialog.showModal();
  syncDialogScroll();
}
document.querySelectorAll('[data-open-quote]').forEach(trigger => trigger.addEventListener('click', () => {
  openDialog(quoteDialog, trigger);
}));
document.querySelectorAll('[data-open-privacy]').forEach(trigger => trigger.addEventListener('click', () => openDialog(privacyDialog, trigger)));
document.querySelectorAll('[data-close-dialog]').forEach(button => button.addEventListener('click', () => button.closest('dialog').close()));
allDialogs.forEach(dialog => {
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => {
    syncDialogScroll();
    const trigger = dialogTriggers.get(dialog);
    if (trigger?.isConnected) trigger.focus();
  });
});

const form = document.querySelector('#quote-form');
const submit = document.querySelector('#quote-submit');
const status = document.querySelector('#form-status');
const emailFallback = document.querySelector('#email-fallback');
let sending = false;
['name', 'company'].forEach(name => {
  const field = form.elements.namedItem(name);
  field.addEventListener('input', () => field.setCustomValidity(''));
  field.addEventListener('change', () => field.setCustomValidity(field.value.trim() ? '' : 'Kérjük, töltsd ki ezt a mezőt.'));
});
form.addEventListener('submit', async event => {
  event.preventDefault();
  if (sending) return;
  ['name', 'company'].forEach(name => {
    const field = form.elements.namedItem(name);
    field.setCustomValidity(field.value.trim() ? '' : 'Kérjük, töltsd ki ezt a mezőt.');
  });
  if (!form.reportValidity()) return;
  const formData = new FormData(form);
  const emailBody = [
    'Egyedi ajánlatkérés – retrótérkép.hu',
    `Név: ${formData.get('name')}`,
    `Cég: ${formData.get('company')}`,
    `E-mail: ${formData.get('email')}`,
    `Telefon: ${formData.get('phone') || '–'}`,
    `Mennyiség: ${formData.get('quantity')} db`,
    `Alkalom: ${formData.get('occasion') || '–'}`,
    '', String(formData.get('message') || '')
  ].join('\n');
  emailFallback.href = `mailto:faragoerno60@gmail.com?subject=${encodeURIComponent('Egyedi ajánlatkérés – retrótérkép.hu')}&body=${encodeURIComponent(emailBody)}`;
  sending = true;
  submit.disabled = true;
  submit.textContent = 'KÜLDÉS…';
  status.textContent = 'Ajánlatkérés küldése…';
  emailFallback.hidden = true;
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 12000);
  try {
    const response = await fetch(form.action, {
      method: 'POST', headers: {'Content-Type': 'application/x-www-form-urlencoded'},
      body: new URLSearchParams(formData).toString(), signal: controller.signal
    });
    if (!response.ok) throw new Error('A kiszolgáló nem igazolta vissza az elküldést.');
    window.location.assign('/koszonjuk.html');
  } catch {
    status.textContent = 'Az elküldést nem sikerült visszaigazolni. Próbáld újra, vagy küldd el az ajánlatkérést e-mailben.';
    emailFallback.hidden = false;
    sending = false;
    submit.disabled = false;
    submit.textContent = 'AJÁNLATKÉRÉS ELKÜLDÉSE';
  } finally {clearTimeout(timeout);}
});

