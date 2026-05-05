const itemsContainer = document.getElementById("container");
const statusMessage = document.getElementById("status-message");

function setStatus(message, type = "info") {
    statusMessage.textContent = message;
    statusMessage.className = `status-message status-${type}`;
}

function createItemCard(item) {
    const itemCard = document.createElement("article");
    itemCard.className = "itemCard";

    itemCard.innerHTML = `
        <img src="${item.imagem}" alt="Preview do cursor ${item.titulo}" loading="lazy" />
        <span class="title">${item.titulo}</span>
        <a href="${item.link}" target="_blank" rel="noopener noreferrer">Ver cursor</a>
    `;

    return itemCard;
}

async function loadItems() {
    try {
        setStatus("Carregando cursores...");

        const response = await fetch("scraped.json");

        if (!response.ok) {
            throw new Error("Nao foi possivel carregar o arquivo scraped.json.");
        }

        const itemsData = await response.json();

        if (!Array.isArray(itemsData) || itemsData.length === 0) {
            setStatus("Nenhum cursor encontrado.", "warning");
            return;
        }

        const fragment = document.createDocumentFragment();
        itemsData.forEach((item) => fragment.appendChild(createItemCard(item)));
        itemsContainer.appendChild(fragment);

        setStatus(`${itemsData.length} cursores carregados com sucesso.`, "success");
    } catch (error) {
        setStatus(error.message, "error");
        console.error("Houve um erro ao carregar os dados:", error);
    }
}

loadItems();
