(function () {
    const scriptEl = document.currentScript;
    if (!scriptEl) return;

    const hasPending = scriptEl.dataset.hasPending === "true";
    const statusUrl = scriptEl.dataset.statusUrl;
    if (!hasPending || !statusUrl) return;

    let attempts = 0;
    const maxAttempts = 30; // ~2 minutes at 4s intervals

    const timer = setInterval(async () => {
        attempts += 1;
        try {
            const res = await fetch(statusUrl, {
                headers: { "X-Requested-With": "XMLHttpRequest" },
            });
            if (!res.ok) return;

            const data = await res.json();
            if (data.has_payment && data.status !== "pending") {
                clearInterval(timer);
                window.location.reload();
            }
        } catch (err) {
            // Ignore transient network hiccups while polling
        }

        if (attempts >= maxAttempts) {
            clearInterval(timer);
        }
    }, 4000);
})();