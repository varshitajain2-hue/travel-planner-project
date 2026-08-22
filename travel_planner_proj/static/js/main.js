/* ==========================================================================
   Travel Planner - global JavaScript
   ========================================================================== */

document.addEventListener('DOMContentLoaded', function () {
  // Auto-dismiss alert messages after 5 seconds
  document.querySelectorAll('.alert.auto-dismiss').forEach(function (alertEl) {
    setTimeout(function () {
      const alert = bootstrap.Alert.getOrCreateInstance(alertEl);
      alert.close();
    }, 5000);
  });

  // Enable Bootstrap tooltips everywhere
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(function (el) {
    new bootstrap.Tooltip(el);
  });

  // Confirm before destructive actions (delete links/buttons)
  document.querySelectorAll('.js-confirm').forEach(function (el) {
    el.addEventListener('click', function (e) {
      const message = el.getAttribute('data-confirm') || 'Are you sure?';
      if (!confirm(message)) {
        e.preventDefault();
      }
    });
  });

  // Packing checklist: toggle "packed" state via AJAX for a snappy feel
  document.querySelectorAll('.js-toggle-packed').forEach(function (checkbox) {
    checkbox.addEventListener('change', function () {
      const url = checkbox.getAttribute('data-url');
      const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;
      const row = checkbox.closest('.packing-item');

      fetch(url, {
        method: 'POST',
        headers: {
          'X-CSRFToken': csrftoken,
          'X-Requested-With': 'XMLHttpRequest',
        },
      })
        .then((res) => res.json())
        .then((data) => {
          row.classList.toggle('packed', data.is_packed);
          const progressBar = document.getElementById('packing-progress-bar');
          if (progressBar) {
            progressBar.style.width = data.progress + '%';
            progressBar.textContent = data.progress + '%';
          }
        })
        .catch(() => {
          // Fall back gracefully - reload so state stays consistent
          window.location.reload();
        });
    });
  });

  // Live client-side star rating preview on review forms
  document.querySelectorAll('.js-rating-select').forEach(function (select) {
    const preview = document.querySelector(select.getAttribute('data-preview'));
    if (!preview) return;
    const renderStars = () => {
      const value = parseInt(select.value, 10) || 0;
      preview.innerHTML = Array.from({ length: 5 }, (_, i) =>
        `<i class="bi ${i < value ? 'bi-star-fill' : 'bi-star'}"></i>`
      ).join('');
    };
    select.addEventListener('change', renderStars);
    renderStars();
  });
});
