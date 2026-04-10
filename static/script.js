// Search (works with current HTML)
const searchInput = document.querySelector('input[name="search"]');

if (searchInput) {
    searchInput.addEventListener("input", function () {
        let value = this.value.toLowerCase();
        let notes = document.querySelectorAll(".note-card");

        notes.forEach(n => {
            let text = n.innerText.toLowerCase();
            n.style.display = text.includes(value) ? "block" : "none";
        });
    });
}

// Open edit modal
function openEdit(id, content) {
    document.getElementById("editModal").style.display = "flex";
    document.getElementById("editText").value = content;
    document.getElementById("editForm").action = "/edit/" + id;
}

// Close modal on outside click
window.onclick = function(event) {
    let modal = document.getElementById("editModal");
    if (event.target == modal) {
        modal.style.display = "none";
    }
}