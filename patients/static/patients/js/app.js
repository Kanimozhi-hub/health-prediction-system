// ====================================
// DELETE CONFIRMATION
// ====================================

function confirmDelete() {

    return confirm(
        "Are you sure you want to delete this patient?"
    );
}

// ====================================
// SEARCH TABLE
// ====================================

function searchPatients() {

    let input =
        document.getElementById("searchInput");

    if (!input) return;

    let filter =
        input.value.toLowerCase();

    let table =
        document.getElementById("patientTable");

    let rows =
        table.getElementsByTagName("tr");

    for (let i = 1; i < rows.length; i++) {

        let text =
            rows[i].textContent.toLowerCase();

        rows[i].style.display =
            text.includes(filter)
            ? ""
            : "none";
    }
}

// ====================================
// AUTO HIDE ALERTS
// ====================================

setTimeout(function () {

    let alerts =
        document.querySelectorAll(".alert");

    alerts.forEach(function(alert){

        alert.style.transition =
            "0.5s";

        alert.style.opacity =
            "0";

        setTimeout(() => {

            alert.remove();

        }, 500);

    });

}, 3000);

// ====================================
// SHOW PASSWORD
// ====================================

function togglePassword() {

    let passwordField =
        document.getElementById("password");

    if (!passwordField) return;

    if (
        passwordField.type ===
        "password"
    ) {

        passwordField.type =
            "text";

    } else {

        passwordField.type =
            "password";
    }
}