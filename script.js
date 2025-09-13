const itemsContainer = document.getElementById('container');

fetch("scraped.json")
    .then(response => {
        if (!response.ok) {
            throw new Error('Não foi possível carregar o arquivo dados.json. Verifique se ele existe.');
        }
        return response.json();
    })
    .then(itemsData => {
        itemsData.forEach(item => {
            const itemCard = document.createElement('div');

            itemCard.className = 'itemCard';

            itemCard.innerHTML = `
                        <img src="${item.imagem}"/>
                        <span class="title">${item.titulo}</span>
                        <a href="${item.link}" target="_blank">Ver Cursor</a>
                    `;

            itemsContainer.appendChild(itemCard);
        });
    })
    .catch(error => {
        itemsContainer.innerHTML = `<p class="text-red-600 text-center">${error.message}</p>`;
        console.error('Houve um erro:', error);
    });