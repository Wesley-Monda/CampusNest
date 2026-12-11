(function () {
    document.addEventListener("DOMContentLoaded", function () {
        const forms = document.querySelectorAll("form[data-submit-guard]");
        forms.forEach((form) => {
            form.addEventListener("submit", function () {
                const btn = form.querySelector("button[type='submit']");
                if (!btn) return;

                const loadingText = btn.dataset.loadingText || "Processing...";
                btn.disabled = true;
                btn.innerHTML =
                    '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>' +
                    loadingText;
            });
        });
    });
})();