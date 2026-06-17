// ── Hamburger menu
const hamburger = document.getElementById('hamburger');
const navLinks = document.querySelector('.nav-links');

if (hamburger) {
  hamburger.addEventListener('click', () => {
    navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
    navLinks.style.flexDirection = 'column';
    navLinks.style.position = 'absolute';
    navLinks.style.top = '64px';
    navLinks.style.left = '0';
    navLinks.style.right = '0';
    navLinks.style.background = 'rgba(11,31,58,0.98)';
    navLinks.style.padding = '16px 24px 24px';
    navLinks.style.gap = '16px';
  });
}

// ── Scroll: nav activo
window.addEventListener('scroll', () => {
  const nav = document.querySelector('.nav');
  if (window.scrollY > 20) {
    nav.style.borderBottomColor = 'rgba(201,168,76,0.35)';
  } else {
    nav.style.borderBottomColor = 'rgba(201,168,76,0.2)';
  }
});

// ── Smooth scroll para links internos
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    e.preventDefault();
    const target = document.querySelector(link.getAttribute('href'));
    if (target) {
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      // Cerrar menu movil si esta abierto
      if (navLinks.style.display === 'flex' && navLinks.style.position === 'absolute') {
        navLinks.style.display = 'none';
      }
    }
  });
});

// ── Animacion de entrada para cards
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = entry.target.classList.contains('pricing-featured')
        ? 'scale(1.04) translateY(0)'
        : 'translateY(0)';
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.card, .project-card, .team-card, .pricing-card').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = el.classList.contains('pricing-featured')
    ? 'scale(1.04) translateY(20px)'
    : 'translateY(20px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});