(function () {
    const LABELS = {
        1: "1 star — Poor",
        2: "2 stars — Fair",
        3: "3 stars — Good",
        4: "4 stars — Very Good",
        5: "5 stars — Excellent",
    };

    function paintStars(buttons, activeValue) {
        buttons.forEach((btn) => {
            const val = Number(btn.dataset.ratingValue);
            const icon = btn.querySelector("i");
            const isSelected = activeValue > 0 && val <= activeValue;

            btn.classList.toggle("is-active", isSelected);
            btn.setAttribute("aria-checked", String(val === activeValue));

            if (icon) {
                icon.classList.toggle("bi-star-fill", isSelected);
                icon.classList.toggle("bi-star", !isSelected);
            }
        });
    }

    document.addEventListener("DOMContentLoaded", function () {
        const widgets = document.querySelectorAll("[data-star-rating]");

        widgets.forEach((widget) => {
            const targetSelector = widget.dataset.targetInput;
            const input = targetSelector
                ? document.querySelector(targetSelector)
                : widget.parentElement.querySelector("input[name='rating'], select[name='rating']");

            if (!input) return;

            // Hide the raw rating field while keeping it in the DOM for form submission & validation
            input.classList.add("d-none");

            const labelEl = widget.querySelector("[data-rating-label]");
            const buttons = Array.from(widget.querySelectorAll("[data-rating-value]"));

            let selectedValue = Number(input.value) || 0;

            const updateLabel = (val) => {
                if (!labelEl) return;
                labelEl.textContent = val > 0 ? LABELS[val] || `${val} out of 5 stars` : "Select a rating (1–5 stars)";
            };

            // Initialize from existing value (e.g., when editing a review or re-rendering after an error)
            paintStars(buttons, selectedValue);
            updateLabel(selectedValue);

            buttons.forEach((btn) => {
                const val = Number(btn.dataset.ratingValue);

                btn.addEventListener("click", function () {
                    selectedValue = val;
                    input.value = String(selectedValue);
                    input.dispatchEvent(new Event("change", { bubbles: true }));
                    paintStars(buttons, selectedValue);
                    updateLabel(selectedValue);
                });

                btn.addEventListener("mouseenter", function () {
                    paintStars(buttons, val);
                    updateLabel(val);
                });
            });

            widget.addEventListener("mouseleave", function () {
                paintStars(buttons, selectedValue);
                updateLabel(selectedValue);
            });
        });
    });
})();