document.addEventListener('DOMContentLoaded', () => {
  const el = document.getElementById('location');
  if (el) el.textContent = 'Вы на странице: ' + location.pathname;
});