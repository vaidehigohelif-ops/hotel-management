const checkInInput = document.querySelector("#check_in");
const checkOutInput = document.querySelector("#check_out");

if (checkInInput && checkOutInput) {
    const today = new Date().toISOString().split("T")[0];
    checkInInput.min = today;
    checkOutInput.min = today;

    checkInInput.addEventListener("change", () => {
        checkOutInput.min = checkInInput.value || today;

        if (checkOutInput.value && checkOutInput.value < checkInInput.value) {
            checkOutInput.value = checkInInput.value;
        }
    });
}

document.querySelectorAll(".delete-form").forEach((form) => {
    form.addEventListener("submit", (event) => {
        const guestName = form.dataset.guestName || "this reservation";
        const confirmed = confirm(`Remove ${guestName} from bookings?`);

        if (!confirmed) {
            event.preventDefault();
        }
    });
});
