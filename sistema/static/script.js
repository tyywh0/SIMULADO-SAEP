// Busca em tempo real para tabelas
function filtrarTabela(inputId, tabelaId) {
    const input = document.getElementById(inputId);
    const filter = input.value.toLowerCase();
    const table = document.getElementById(tabelaId);
    const tr = table.getElementsByTagName("tr");

    for (let i = 0; i < tr.length; i++) {
        let text = tr[i].innerText.toLowerCase();
        tr[i].style.display = text.includes(filter) ? "" : "none";
    }
}

// Confirmação antes de excluir produto
function confirmarExclusao(url) {
    if (confirm("Tem certeza que deseja excluir este produto?")) {
        window.location.href = url;
    }
}
