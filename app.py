"""
Gerenciador de Livros - Aplicação Flask
Sistema para gerenciar livros com operações CRUD completas
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

# Inicialização da aplicação Flask
app = Flask(__name__)
app.secret_key = 'chave_secreta_para_flash_messages'  # Necessária para mensagens flash

# Banco de dados em memória (lista)
livros = []

# Contador global para gerar IDs únicos
proximo_id = 1


class Livro:
    """
    Classe que representa um livro no sistema.
    Utiliza atributos privados e property/setter para validação.
    """
    
    def __init__(self, id_livro, titulo, autor, isbn, ano, preco):
        """
        Construtor da classe Livro.
        
        Args:
            id_livro (int): Identificador único do livro
            titulo (str): Título do livro
            autor (str): Nome do autor
            isbn (str): Código ISBN do livro
            ano (int): Ano de publicação
            preco (float): Preço do livro (deve ser >= 0)
        """
        self._id = id_livro
        self._titulo = titulo
        self._autor = autor
        self._isbn = isbn
        self._ano = ano
        self.preco = preco  # Usa o setter para validar
    
    # Property para acessar o ID
    @property
    def id(self):
        """Retorna o ID do livro."""
        return self._id
    
    # Property para acessar o título
    @property
    def titulo(self):
        """Retorna o título do livro."""
        return self._titulo
    
    @titulo.setter
    def titulo(self, valor):
        """Define o título do livro."""
        self._titulo = valor
    
    # Property para acessar o autor
    @property
    def autor(self):
        """Retorna o autor do livro."""
        return self._autor
    
    @autor.setter
    def autor(self, valor):
        """Define o autor do livro."""
        self._autor = valor
    
    # Property para acessar o ISBN
    @property
    def isbn(self):
        """Retorna o ISBN do livro."""
        return self._isbn
    
    @isbn.setter
    def isbn(self, valor):
        """Define o ISBN do livro."""
        self._isbn = valor
    
    # Property para acessar o ano
    @property
    def ano(self):
        """Retorna o ano de publicação."""
        return self._ano
    
    @ano.setter
    def ano(self, valor):
        """Define o ano de publicação."""
        self._ano = valor
    
    # Property para acessar o preço com validação
    @property
    def preco(self):
        """Retorna o preço do livro."""
        return self._preco
    
    @preco.setter
    def preco(self, valor):
        """
        Define o preço do livro com validação.
        Levanta ValueError se o preço for negativo.
        Trata strings vazias e None como 0.0.
        
        Args:
            valor (float, str, None): Novo preço do livro
            
        Raises:
            ValueError: Se o preço for menor que zero ou não for um número válido
        """
        # Trata strings vazias e None como 0.0
        if valor is None or (isinstance(valor, str) and valor.strip() == ''):
            self._preco = 0.0
            return
        
        try:
            valor_float = float(valor)
            if valor_float < 0:
                raise ValueError("O preço não pode ser negativo!")
            self._preco = valor_float
        except (ValueError, TypeError):
            raise ValueError("O preço deve ser um número válido!")
    
    def to_dict(self):
        """
        Converte o objeto Livro para um dicionário.
        Útil para passar dados para templates.
        
        Returns:
            dict: Dicionário com os dados do livro
        """
        return {
            'id': self._id,
            'titulo': self._titulo,
            'autor': self._autor,
            'isbn': self._isbn,
            'ano': self._ano,
            'preco': self._preco
        }
    
    def __str__(self):
        """Representação em string do livro."""
        return f"Livro(id={self._id}, titulo='{self._titulo}', autor='{self._autor}')"


def buscar_livro_por_id(id_livro):
    """
    Busca um livro na lista pelo ID.
    
    Args:
        id_livro (int): ID do livro a ser buscado
        
    Returns:
        Livro ou None: O livro encontrado ou None se não existir
    """
    for livro in livros:
        if livro.id == id_livro:
            return livro
    return None


@app.route('/')
def index():
    """
    Rota principal que exibe a página inicial.
    Todas as funcionalidades estarão nesta única página.
    
    Returns:
        render_template: Renderiza o template index.html
    """
    # Seção padrão é 'home' (menu inicial)
    secao = request.args.get('secao', 'home')
    return render_template('index.html', livros=livros, secao=secao)


@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    """
    Rota para cadastrar um novo livro.
    GET: Exibe o formulário de cadastro
    POST: Processa o formulário e adiciona o livro à lista
    
    Returns:
        render_template ou redirect: Formulário ou redirecionamento após cadastro
    """
    global proximo_id
    
    if request.method == 'POST':
        try:
            # Obtém dados do formulário
            titulo = request.form.get('titulo', '').strip()
            autor = request.form.get('autor', '').strip()
            isbn = request.form.get('isbn', '').strip()
            ano = request.form.get('ano', '').strip()
            preco = request.form.get('preco', '').strip()
            
            # Validação de campos obrigatórios
            if not titulo:
                flash('Erro: O título é obrigatório!', 'danger')
                return render_template('index.html', livros=livros, secao='cadastrar', 
                                     form_data=request.form)
            
            if not autor:
                flash('Erro: O autor é obrigatório!', 'danger')
                return render_template('index.html', livros=livros, secao='cadastrar', 
                                     form_data=request.form)
            
            if not isbn:
                flash('Erro: O ISBN é obrigatório!', 'danger')
                return render_template('index.html', livros=livros, secao='cadastrar', 
                                     form_data=request.form)
            
            # Validação do ano
            try:
                ano_int = int(ano) if ano else 0
                if ano_int < 0 or ano_int > datetime.now().year + 1:
                    raise ValueError("Ano inválido!")
            except ValueError:
                flash('Erro: O ano deve ser um número válido!', 'danger')
                return render_template('index.html', livros=livros, secao='cadastrar', 
                                     form_data=request.form)
            
            # Cria novo livro (o setter do preço faz a validação)
            novo_livro = Livro(proximo_id, titulo, autor, isbn, ano_int, preco)
            livros.append(novo_livro)
            proximo_id += 1
            
            flash('Livro cadastrado com sucesso!', 'success')
            return redirect(url_for('index', secao='listar'))
            
        except ValueError as e:
            # Tratamento de exceção para valores inválidos
            flash(f'Erro: {str(e)}', 'danger')
            return render_template('index.html', livros=livros, secao='cadastrar', 
                                 form_data=request.form)
        except Exception as e:
            # Tratamento genérico de exceções
            flash(f'Erro inesperado: {str(e)}', 'danger')
            return render_template('index.html', livros=livros, secao='cadastrar', 
                                 form_data=request.form)
    else:
        # GET: mostra o formulário de cadastro
        return render_template('index.html', livros=livros, secao='cadastrar')


@app.route('/listar')
def listar():
    """
    Rota para listar todos os livros cadastrados.
    
    Returns:
        render_template: Renderiza a página com a lista de livros
    """
    return render_template('index.html', livros=livros, secao='listar')


@app.route('/buscar', methods=['GET', 'POST'])
def buscar():
    """
    Rota para buscar livros.
    GET: Exibe o formulário de busca
    POST: Processa a busca e exibe resultados
    
    Returns:
        render_template: Formulário de busca ou resultados
    """
    if request.method == 'POST':
        try:
            termo_busca = request.form.get('termo_busca', '').strip().lower()
            livros_encontrados = []
            
            if termo_busca:
                # Busca por título, autor ou ISBN (case-insensitive)
                for livro in livros:
                    if (termo_busca in livro.titulo.lower() or
                        termo_busca in livro.autor.lower() or
                        termo_busca in livro.isbn.lower()):
                        livros_encontrados.append(livro)
                
                return render_template('index.html', livros=livros, secao='buscar',
                                     livros_encontrados=livros_encontrados, 
                                     termo_busca=termo_busca)
            else:
                flash('Por favor, digite um termo para buscar!', 'warning')
                return render_template('index.html', livros=livros, secao='buscar')
                
        except Exception as e:
            flash(f'Erro ao buscar: {str(e)}', 'danger')
            return render_template('index.html', livros=livros, secao='buscar')
    else:
        # GET: mostra o formulário de busca
        return render_template('index.html', livros=livros, secao='buscar')


@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    """
    Rota para editar um livro existente.
    GET: Exibe formulário pré-preenchido com dados do livro
    POST: Processa a edição e atualiza o livro
    
    Args:
        id (int): ID do livro a ser editado
        
    Returns:
        render_template ou redirect: Formulário de edição ou redirecionamento
    """
    try:
        # Busca o livro pelo ID
        livro = buscar_livro_por_id(id)
        
        # Tratamento de exceção: livro não encontrado
        if livro is None:
            flash(f'Erro: Livro com ID {id} não encontrado!', 'danger')
            return redirect(url_for('index', secao='listar'))
        
        if request.method == 'POST':
            try:
                # Obtém dados do formulário
                titulo = request.form.get('titulo', '').strip()
                autor = request.form.get('autor', '').strip()
                isbn = request.form.get('isbn', '').strip()
                ano = request.form.get('ano', '').strip()
                preco = request.form.get('preco', '').strip()
                
                # Validação de campos obrigatórios
                if not titulo:
                    flash('Erro: O título é obrigatório!', 'danger')
                    return render_template('index.html', livros=livros, secao='editar',
                                         livro=livro, form_data=request.form)
                
                if not autor:
                    flash('Erro: O autor é obrigatório!', 'danger')
                    return render_template('index.html', livros=livros, secao='editar',
                                         livro=livro, form_data=request.form)
                
                if not isbn:
                    flash('Erro: O ISBN é obrigatório!', 'danger')
                    return render_template('index.html', livros=livros, secao='editar',
                                         livro=livro, form_data=request.form)
                
                # Validação do ano
                try:
                    ano_int = int(ano) if ano else 0
                    if ano_int < 0 or ano_int > datetime.now().year + 1:
                        raise ValueError("Ano inválido!")
                except ValueError:
                    flash('Erro: O ano deve ser um número válido!', 'danger')
                    return render_template('index.html', livros=livros, secao='editar',
                                         livro=livro, form_data=request.form)
                
                # Atualiza os atributos do livro (o setter do preço faz a validação)
                livro.titulo = titulo
                livro.autor = autor
                livro.isbn = isbn
                livro.ano = ano_int
                livro.preco = preco  # Usa o setter para validar
                
                flash('Livro editado com sucesso!', 'success')
                return redirect(url_for('index', secao='listar'))
                
            except ValueError as e:
                # Tratamento de exceção para valores inválidos (ex: preço negativo)
                flash(f'Erro: {str(e)}', 'danger')
                return render_template('index.html', livros=livros, secao='editar',
                                     livro=livro, form_data=request.form)
            except Exception as e:
                flash(f'Erro inesperado: {str(e)}', 'danger')
                return render_template('index.html', livros=livros, secao='editar',
                                     livro=livro, form_data=request.form)
        else:
            # GET: mostra o formulário pré-preenchido
            secao = request.args.get('secao', 'editar')
            return render_template('index.html', livros=livros, secao=secao, livro=livro)
            
    except Exception as e:
        # Tratamento genérico de exceções
        flash(f'Erro ao editar: {str(e)}', 'danger')
        return redirect(url_for('index', secao='listar'))


@app.route('/excluir/<int:id>')
def excluir(id):
    """
    Rota para excluir um livro.
    
    Args:
        id (int): ID do livro a ser excluído
        
    Returns:
        redirect: Redireciona para a listagem após exclusão
    """
    try:
        # Busca o livro pelo ID
        livro = buscar_livro_por_id(id)
        
        # Tratamento de exceção: livro não encontrado
        if livro is None:
            flash(f'Erro: Livro com ID {id} não encontrado!', 'danger')
            return redirect(url_for('index', secao='listar'))
        
        # Remove o livro da lista
        livros.remove(livro)
        flash(f'Livro "{livro.titulo}" excluído com sucesso!', 'success')
        
    except ValueError:
        # Tratamento de exceção se o livro não estiver na lista
        flash(f'Erro: Livro com ID {id} não encontrado!', 'danger')
    except Exception as e:
        # Tratamento genérico de exceções
        flash(f'Erro ao excluir: {str(e)}', 'danger')
    
    return redirect(url_for('index', secao='listar'))


# Executa a aplicação
if __name__ == '__main__':
    app.run(debug=True)

