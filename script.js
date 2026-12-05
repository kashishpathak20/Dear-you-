
document.addEventListener("DOMContentLoaded", () => {

    const giftButton = document.getElementById("giftButton");
    const letterSection = document.getElementById("letterSection");
    const giftText = document.getElementById("giftText");

    if (!giftButton || !letterSection) return;

    giftButton.addEventListener("click", () => {

        const isOpen = letterSection.hidden;

        letterSection.hidden = !isOpen;

        giftButton.classList.toggle("opened", isOpen);

        giftButton.setAttribute("aria-expanded", String(isOpen));

        giftText.textContent = isOpen
            ? "Your surprise is open ♡"
            : "Tap to open your gift ♡";

        if (isOpen) {
            setTimeout(() => {
                letterSection.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }, 150);
        }

    });

});
