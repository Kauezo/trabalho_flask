/**
 * JavaScript para controle de navegação entre seções
 * Mostra/esconde as diferentes seções da página única
 */

/**
 * Função para mostrar apenas a seção desejada e esconder as outras
 * @param {string} secao - Nome da seção a ser mostrada ('home', 'cadastrar', 'listar', 'buscar', 'editar')
 */
function mostrarSecao(secao) {
    // Lista de todas as seções disponíveis
    const secoes = ['home', 'cadastrar', 'listar', 'buscar', 'editar'];
    
    // Esconde todas as seções
    secoes.forEach(function(nomeSecao) {
        const elemento = document.getElementById('secao-' + nomeSecao);
        if (elemento) {
            elemento.style.display = 'none';
        }
    });
    
    // Mostra apenas a seção solicitada
    const secaoSelecionada = document.getElementById('secao-' + secao);
    if (secaoSelecionada) {
        secaoSelecionada.style.display = 'block';
    }
    
    // Atualiza a URL sem recarregar a página (opcional)
    if (history.pushState) {
        const novaUrl = window.location.protocol + "//" + window.location.host + window.location.pathname + '?secao=' + secao;
        window.history.pushState({path: novaUrl}, '', novaUrl);
    }
}

/**
 * Função para redirecionar para a página de edição
 * Carrega os dados do livro e mostra a seção de edição
 * @param {number} id - ID do livro a ser editado
 */
function editarLivro(id) {
    // Redireciona para a rota de edição que carregará os dados
    window.location.href = '/editar/' + id + '?secao=editar';
}

