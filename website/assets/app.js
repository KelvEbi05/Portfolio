const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#site-nav');
menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!open));
  navigation.dataset.open = String(!open);
});
navigation?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
  menuButton.setAttribute('aria-expanded', 'false');
  navigation.dataset.open = 'false';
}));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
    menuButton.setAttribute('aria-expanded', 'false');
    navigation.dataset.open = 'false';
    menuButton.focus();
  }
});

const cards = [...document.querySelectorAll('[data-categories]')];
document.querySelectorAll('[data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    const filter = button.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(item => {
      const active = item === button;
      item.classList.toggle('active', active);
      item.setAttribute('aria-pressed', String(active));
    });
    let count = 0;
    cards.forEach(card => {
      const visible = filter === 'all' || card.dataset.categories.split(' ').includes(filter);
      card.hidden = !visible;
      if (visible) count++;
    });
    document.querySelector('.filter-count').textContent = `${count} ${count === 1 ? 'project' : 'projects'}`;
  });
});

const dialog = document.querySelector('.image-dialog');
let previousImageButton;
document.querySelectorAll('[data-image]').forEach(button => {
  button.addEventListener('click', () => {
    previousImageButton = button;
    const image = document.querySelector('#dialog-image');
    image.src = button.dataset.image;
    image.alt = button.dataset.caption;
    document.querySelector('#image-caption').textContent = button.dataset.caption;
    document.querySelector('#full-image').href = button.dataset.image;
    dialog.showModal();
    document.body.classList.add('dialog-open');
  });
});
document.querySelector('.dialog-close')?.addEventListener('click', () => dialog.close());
dialog?.addEventListener('click', event => {
  if (event.target === dialog) {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  }
});
dialog?.addEventListener('close', () => {
  document.body.classList.remove('dialog-open');
  previousImageButton?.focus();
});

document.querySelector('.copy-email')?.addEventListener('click', async event => {
  const status = document.querySelector('.copy-status');
  try {
    await navigator.clipboard.writeText(event.currentTarget.dataset.email);
    status.textContent = 'Email address copied.';
  } catch {
    status.textContent = 'Use the email link above to start a conversation.';
  }
});
