const searchInput = document.getElementById("software-search");
const filterButtons = document.querySelectorAll("[data-filter]");
const softwareCards = document.querySelectorAll(".software-card");
const emptyState = document.getElementById("software-empty-state");
const countElement = document.getElementById("software-count");

let activeFilter = "Todos";

function normalize(value) {
    return (value || "").toLowerCase();
}

function updateCatalog() {
    if (!softwareCards.length) {
        return;
    }

    const searchTerm = normalize(searchInput?.value);
    let visibleCount = 0;

    softwareCards.forEach((card) => {
        const searchableText = [
            card.dataset.name,
            card.dataset.summary,
            card.dataset.owner,
            card.dataset.manufacturer,
            card.dataset.status,
        ]
            .join(" ")
            .toLowerCase();

        const matchesFilter =
            activeFilter === "Todos" || card.dataset.category === activeFilter;
        const matchesSearch = !searchTerm || searchableText.includes(searchTerm);
        const shouldShow = matchesFilter && matchesSearch;

        card.hidden = !shouldShow;
        if (shouldShow) {
            visibleCount += 1;
        }
    });

    if (countElement) {
        countElement.textContent = String(visibleCount);
    }

    if (emptyState) {
        emptyState.hidden = visibleCount > 0;
    }
}

if (searchInput) {
    searchInput.addEventListener("input", updateCatalog);
}

filterButtons.forEach((button) => {
    button.addEventListener("click", () => {
        activeFilter = button.dataset.filter || "Todos";

        filterButtons.forEach((pill) => {
            pill.classList.toggle("is-active", pill === button);
        });

        updateCatalog();
    });
});

updateCatalog();
