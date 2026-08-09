// GHARPATTI BAA - main.js

document.addEventListener('DOMContentLoaded', function () {

    // Confirm before any destructive form submission (delete house, etc.)
    document.querySelectorAll('form[data-confirm]').forEach(function (form) {
        form.addEventListener('submit', function (e) {
            const message = form.getAttribute('data-confirm');
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });

    // Disable submit buttons on click to prevent double-submission,
    // and show a lightweight loading state
    document.querySelectorAll('form').forEach(function (form) {
        form.addEventListener('submit', function () {
            const btn = form.querySelector('button[type="submit"]');
            if (btn && !btn.disabled) {
                btn.dataset.originalText = btn.innerHTML;
                btn.disabled = true;
                btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span> Please wait...';
            }
        });
    });

    // Auto-dismiss alerts after 5 seconds
    document.querySelectorAll('.alert').forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            bsAlert.close();
        }, 5000);
    });

    // Image preview for file inputs (Add/Edit House forms)
    document.querySelectorAll('input[type="file"]').forEach(function (input) {
        input.addEventListener('change', function () {
            const file = input.files[0];
            if (!file) return;

            let preview = input.parentElement.querySelector('.image-preview');
            if (!preview) {
                preview = document.createElement('img');
                preview.className = 'image-preview img-fluid rounded mt-2';
                preview.style.maxHeight = '200px';
                input.parentElement.appendChild(preview);
            }
            preview.src = URL.createObjectURL(file);
        });
    });

    console.log('GHARPATTI BAA loaded.');
});