/* ═══════════════════════════════════════════════════════════
   НАВИГАТОР СУБСИДИЙ — Frontend Logic
   ═══════════════════════════════════════════════════════════ */

const CATEGORY_SLUG = {
  'Семья и дети': 'family',
  'Жильё и ЖКХ':  'housing',
  'Здоровье':      'health',
  'Образование':   'edu',
  'Занятость':     'work',
  'Пенсия':        'pension',
  'Малоимущим':    'poor',
};

const SCAN_MESSAGES = [
  'Проверяю льготы для семей...',
  'Анализирую жилищные программы...',
  'Проверяю социальные выплаты...',
  'Ищу образовательные субсидии...',
  'Проверяю пенсионные льготы...',
  'Анализирую льготы по занятости...',
  'Финальная проверка...',
];

let activeCategory = 'all';
let allBenefits = [];

// ─── CHILDREN TOGGLE ─────────────────────────────────────────────────────────
document.getElementById('children-input').addEventListener('input', function () {
  const grp = document.getElementById('youngest-age-group');
  grp.style.display = this.value > 0 ? 'flex' : 'none';
});

// ─── FORM SUBMIT ──────────────────────────────────────────────────────────────
document.getElementById('profile-form').addEventListener('submit', async function (e) {
  e.preventDefault();
  const fd = new FormData(this);
  const profile = {
    age:               fd.get('age'),
    income:            fd.get('income'),
    children:          fd.get('children') || '0',
    youngest_child_age: fd.get('youngest_child_age') || '99',
    married:           fd.get('married'),
    employed:          fd.get('employed'),
    disability:        this.querySelector('[name=disability]').checked,
    veteran:           this.querySelector('[name=veteran]').checked,
    student:           this.querySelector('[name=student]').checked,
  };

  showScanning();
  await runScanAnimation();

  try {
    const res = await fetch('/api/match', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(profile),
    });
    const data = await res.json();
    allBenefits = data.benefits;
    showResults(data);
  } catch (err) {
    console.error(err);
    hideScanning();
    alert('Ошибка соединения. Попробуйте снова.');
  }
});

// ─── SCANNING ANIMATION ───────────────────────────────────────────────────────
function showScanning() {
  document.getElementById('form-section').classList.add('hidden');
  const s = document.getElementById('scanning');
  s.classList.remove('hidden');
  window.scrollTo({ top: s.offsetTop - 100, behavior: 'smooth' });
}

function hideScanning() {
  document.getElementById('scanning').classList.add('hidden');
}

async function runScanAnimation() {
  const bar      = document.querySelector('.scan-bar');
  const msgEl    = document.querySelector('.scanning-text');
  const total    = 2200;
  const steps    = SCAN_MESSAGES.length;
  const interval = total / steps;

  for (let i = 0; i < steps; i++) {
    msgEl.style.opacity = '0';
    await delay(80);
    msgEl.textContent = SCAN_MESSAGES[i];
    msgEl.style.transition = 'opacity 0.3s';
    msgEl.style.opacity = '1';
    bar.style.width = ((i + 1) / steps * 100) + '%';
    await delay(interval);
  }
  await delay(200);
}

function delay(ms) {
  return new Promise(r => setTimeout(r, ms));
}

// ─── RENDER RESULTS ───────────────────────────────────────────────────────────
function showResults(data) {
  hideScanning();

  const section = document.getElementById('results');
  section.classList.remove('hidden');
  window.scrollTo({ top: section.offsetTop - 80, behavior: 'smooth' });

  animateCount(data.total);
  buildCategoryFilter(data.benefits);
  renderCards(data.benefits);
  lucide.createIcons();
}

function animateCount(target) {
  const el = document.getElementById('found-count');
  let current = 0;
  const step  = Math.max(1, Math.floor(target / 30));
  const timer = setInterval(() => {
    current = Math.min(current + step, target);
    el.textContent = current;
    if (current >= target) clearInterval(timer);
  }, 40);
}

function buildCategoryFilter(benefits) {
  const cats = ['all', ...new Set(benefits.map(b => b.category))];
  const el   = document.getElementById('categories-filter');
  el.innerHTML = '';

  cats.forEach(cat => {
    const btn = document.createElement('button');
    btn.className   = 'cat-btn' + (cat === 'all' ? ' active' : '');
    btn.textContent = cat === 'all' ? '✦ Все категории' : cat;
    btn.onclick = () => {
      activeCategory = cat;
      el.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      filterCards();
    };
    el.appendChild(btn);
  });
}

function filterCards() {
  const grid  = document.getElementById('benefits-grid');
  const cards = grid.querySelectorAll('.benefit-card');
  cards.forEach(card => {
    const show = activeCategory === 'all' || card.dataset.category === activeCategory;
    card.style.display = show ? 'flex' : 'none';
  });
}

function renderCards(benefits) {
  const grid = document.getElementById('benefits-grid');
  grid.innerHTML = '';

  benefits.forEach((b, i) => {
    const card = document.createElement('div');
    card.className       = `benefit-card ${b.priority}`;
    card.dataset.category = b.category;
    card.style.animationDelay = `${i * 60}ms`;

    const slug = CATEGORY_SLUG[b.category] || 'family';

    card.innerHTML = `
      <div class="card-top">
        <div class="card-icon">
          <i data-lucide="${b.icon}"></i>
        </div>
        <span class="category-badge cat-${slug}">${b.category}</span>
      </div>
      <div class="benefit-name">${b.name}</div>
      <div class="benefit-desc">${b.description}</div>
      <div class="card-footer">
        <span class="benefit-amount">${b.amount}</span>
        <a href="${b.gosuslugi}" target="_blank" rel="noopener" class="btn-gosuslugi">
          Госуслуги <i data-lucide="external-link"></i>
        </a>
      </div>
    `;

    grid.appendChild(card);
  });
}

// ─── RESET ────────────────────────────────────────────────────────────────────
function resetForm() {
  document.getElementById('results').classList.add('hidden');
  document.getElementById('profile-form').reset();
  document.getElementById('youngest-age-group').style.display = 'none';
  document.getElementById('found-count').textContent = '0';
  allBenefits = [];

  const formSection = document.getElementById('form-section');
  formSection.classList.remove('hidden');
  window.scrollTo({ top: formSection.offsetTop - 80, behavior: 'smooth' });

  lucide.createIcons();
}
