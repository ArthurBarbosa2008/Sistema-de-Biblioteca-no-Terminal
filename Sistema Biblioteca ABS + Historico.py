# ===========================================================
# SISTEMA DE CADASTRO E GERENCIAMENTO DE BIBLIOTECA ABS 
# ===========================================================

import json
import os
from datetime import datetime

ARQUIVO_DADOS = "biblioteca_estoque_v2.json"


# ---------------------------------------------------------------------
# REGRA DE NEGÓCIO: CÁLCULO AUTOMÁTICO DO STATUS
# ---------------------------------------------------------------------

def atualizar_status_livro(livro):
    """Define o status como 'Disponível' se houver ao menos 1 exemplar livre."""
    disponiveis = livro["quantidade_total"] - livro["emprestados"]
    if disponiveis >= 1:
        livro["status"] = "Disponível"
    else:
        livro["status"] = "Emprestado"


# ---------------------------------------------------------------------
# CATÁLOGO INICIAL (30 LIVROS COM EDIÇÃO E CONTROLE DE EXEMPLARES)
# ---------------------------------------------------------------------

def obter_catalogo_inicial():
    """Retorna uma lista com 30 livros populares com edição, quantidade e emprestados."""
    livros_base = [
        # Romance
        ("9788535914849", "Dom Casmurro", "Machado de Assis", "Romance", 1899, "1ª Edição", 4, 1),
        ("9788544001820", "Orgulho e Preconceito", "Jane Austen", "Romance", 1813, "2ª Edição", 3, 0),
        ("9788580572261", "A Culpa é das Estrelas", "John Green", "Romance", 2012, "1ª Edição", 2, 2),
        ("9788537815427", "O Morro dos Ventos Uivantes", "Emily Brontë", "Romance", 1847, "3ª Edição", 2, 0),
        ("9788580573299", "Como Eu Era Antes de Você", "Jojo Moyes", "Romance", 2012, "1ª Edição", 3, 1),
        ("9788535911695", "Capitães da Areia", "Jorge Amado", "Romance", 1937, "4ª Edição", 5, 2),

        # Infantojuvenil
        ("9788595081512", "O Pequeno Príncipe", "Antoine de Saint-Exupéry", "Infantojuvenil", 1943, "Edição de Luxo", 6, 2),
        ("9788598078397", "Percy Jackson e o Ladrão de Raios", "Rick Riordan", "Infantojuvenil", 2005, "1ª Edição", 3, 3),
        ("9788598078175", "A Menina que Roubava Livros", "Markus Zusak", "Infantojuvenil", 2005, "2ª Edição", 2, 0),
        ("9788551006757", "Coraline", "Neil Gaiman", "Infantojuvenil", 2002, "1ª Edição", 2, 1),
        ("9788576831303", "Diário de um Banana", "Jeff Kinney", "Infantojuvenil", 2007, "1ª Edição", 4, 1),
        ("9788537815298", "Alice no País das Maravilhas", "Lewis Carroll", "Infantojuvenil", 1865, "Edição Comentada", 3, 0),

        # Ficção Científica
        ("9788576573135", "Duna", "Frank Herbert", "Ficção Científica", 1965, "1ª Edição", 3, 1),
        ("9788535914840", "1984", "George Orwell", "Ficção Científica", 1949, "2ª Edição", 4, 4),
        ("9788525056009", "Admirável Mundo Novo", "Aldous Huxley", "Ficção Científica", 1932, "3ª Edição", 2, 0),
        ("9788525052247", "Fahrenheit 451", "Ray Bradbury", "Ficção Científica", 1953, "1ª Edição", 2, 1),
        ("9788599296578", "O Guia do Mochileiro das Galáxias", "Douglas Adams", "Ficção Científica", 1979, "1ª Edição", 3, 0),
        ("9788576572008", "Eu, Robô", "Isaac Asimov", "Ficção Científica", 1950, "2ª Edição", 2, 0),

        # Fantasia
        ("9788595084742", "O Hobbit", "J.R.R. Tolkien", "Fantasia", 1937, "1ª Edição", 4, 2),
        ("9788532530783", "Harry Potter e a Pedra Filosofal", "J.K. Rowling", "Fantasia", 1997, "1ª Edição", 5, 5),
        ("9788595084759", "O Senhor dos Anéis: A Sociedade do Anel", "J.R.R. Tolkien", "Fantasia", 1954, "2ª Edição", 3, 1),
        ("9788578270698", "As Crônicas de Nárnia", "C.S. Lewis", "Fantasia", 1950, "Volume Único", 2, 0),
        ("9788599296493", "O Nome do Vento", "Patrick Rothfuss", "Fantasia", 2007, "1ª Edição", 2, 1),
        ("9788556510785", "A Guerra dos Tronos", "George R.R. Martin", "Fantasia", 1996, "1ª Edição", 3, 0),

        # Terror
        ("9788560280940", "It: A Coisa", "Stephen King", "Terror", 1986, "1ª Edição", 2, 2),
        ("9788581050485", "O Iluminado", "Stephen King", "Terror", 1977, "2ª Edição", 3, 1),
        ("9788537815434", "Drácula", "Bram Stoker", "Terror", 1897, "Edição Especial", 2, 0),
        ("9788537815441", "Frankenstein", "Mary Shelley", "Terror", 1818, "2ª Edição", 2, 0),
        ("9788577346639", "O Chamado de Cthulhu", "H.P. Lovecraft", "Terror", 1928, "1ª Edição", 1, 0),
        ("9788581051949", "O Cemitério", "Stephen King", "Terror", 1983, "1ª Edição", 2, 1)
    ]

    acervo_inicial = []
    for isbn, titulo, autor, genero, ano, edicao, qtd_total, emprestados in livros_base:
        livro = {
            "isbn": isbn,
            "titulo": titulo,
            "autor": autor,
            "genero": genero,
            "ano": ano,
            "edicao": edicao,
            "quantidade_total": qtd_total,
            "emprestados": emprestados,
            "status": ""
        }
        atualizar_status_livro(livro)
        acervo_inicial.append(livro)

    return acervo_inicial


# ---------------------------------------------------------------------
# FUNÇÕES DE PERSISTÊNCIA EM ARQUIVO (JSON)
# ---------------------------------------------------------------------

def salvar_dados(acervo):
    """Grava a lista do acervo no arquivo JSON."""
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(acervo, arquivo, ensure_ascii=False, indent=4)


def carregar_dados():
    """Carrega os dados salvos ou inicializa o acervo com o catálogo padrão."""
    if not os.path.exists(ARQUIVO_DADOS):
        acervo = obter_catalogo_inicial()
        salvar_dados(acervo)
        print("\nCatálogo inicial de 30 livros carregado!")
        return acervo

    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            acervo = json.load(arquivo)

        if not acervo or not isinstance(acervo, list):
            acervo = obter_catalogo_inicial()
            salvar_dados(acervo)
            print("\nAcervo vazio detectado. Catálogo inicial carregado!")

        return acervo

    except json.JSONDecodeError:
        print("\nAviso: arquivo de dados corrompido.")
        print("Restaurando catálogo inicial...\n")
        acervo = obter_catalogo_inicial()
        salvar_dados(acervo)
        return acervo


# ---------------------------------------------------------------------
# FUNÇÕES AUXILIARES DE ENTRADA CANCELÁVEL E BUSCA
# ---------------------------------------------------------------------

def ler_texto_cancelavel(mensagem):
    """Solicita texto não vazio. Retorna None se o usuário digitar '0' para cancelar."""
    while True:
        texto = input(f"{mensagem} (ou '0' para cancelar): ").strip()
        if texto == "0":
            return None
        if texto:
            return texto
        print("Erro: este campo não pode ficar vazio.")


def limpar_isbn(texto):
    """Remove hífens e espaços do ISBN e converte para maiúsculas."""
    return texto.replace("-", "").replace(" ", "").upper()


def validar_formato_isbn(isbn):
    """Verifica se o ISBN possui 10 ou 13 dígitos válidos."""
    if len(isbn) == 13 and isbn.isdigit():
        return True
    if len(isbn) == 10 and isbn[:9].isdigit() and (isbn[9].isdigit() or isbn[9] == "X"):
        return True
    return False


def ler_isbn_unico_cancelavel(acervo):
    """Solicita ISBN válido e inédito. Retorna None se o usuário digitar '0' para cancelar."""
    while True:
        entrada = input("1/8 - ISBN de 10 ou 13 dígitos (ou '0' para cancelar): ").strip()
        if entrada == "0":
            return None
        isbn = limpar_isbn(entrada)

        if not validar_formato_isbn(isbn):
            print("Erro: ISBN inválido. Informe 10 ou 13 dígitos numéricos.")
            continue

        livro_existente = buscar_livro_por_isbn(acervo, isbn)
        if livro_existente is not None:
            print(
                f"Erro: o ISBN {isbn} já pertence ao livro '{livro_existente['titulo']}'. "
                "Para alterar exemplares, use a opção 'Editar livro' no menu."
            )
            continue

        return isbn


def ler_inteiro_cancelavel(mensagem, minimo, maximo=None, permitir_zero_valor=False):
    """
    Solicita um inteiro dentro do intervalo.
    Se permitir_zero_valor=True, o usuário digita 'sair' para cancelar.
    Caso contrário, digitar '0' cancela e retorna None.
    """
    comando_saida = "sair" if permitir_zero_valor else "0"
    while True:
        entrada = input(f"{mensagem} (ou '{comando_saida}' para cancelar): ").strip().lower()
        if entrada == comando_saida:
            return None
        if entrada.isdigit():
            valor = int(entrada)
            if valor >= minimo and (maximo is None or valor <= maximo):
                return valor
        if maximo is None:
            print(f"Erro: digite um número inteiro maior ou igual a {minimo}.")
        else:
            print(f"Erro: digite um número inteiro entre {minimo} e {maximo}.")


def deseja_continuar(acao_texto):
    """Pergunta se o usuário deseja repetir a ação atual ou voltar ao menu principal."""
    print("\n" + "-" * 40)
    print(f"1. {acao_texto}")
    print("2. Voltar ao menu principal")
    while True:
        escolha = input("Escolha uma opção (1 ou 2): ").strip()
        if escolha == "1":
            return True
        elif escolha == "2":
            return False
        print("Erro: digite 1 para continuar ou 2 para voltar ao menu.")


def buscar_livro_por_isbn(acervo, isbn_procurado):
    """Retorna um livro pelo ISBN exato (ignorando hífens)."""
    isbn_limpo = limpar_isbn(isbn_procurado)
    for livro in acervo:
        if livro["isbn"] == isbn_limpo:
            return livro
    return None


def obter_titulo_ordenacao(livro):
    """Retorna o título em minúsculas para ordenação alfabética."""
    return livro["titulo"].lower()


def selecionar_livro_para_operacao(acervo, nome_operacao):
    """
    Permite localizar um livro por ISBN, Título, Autor ou Gênero.
    Se houver múltiplos resultados, permite escolher pelo número da lista.
    Retorna o dicionário do livro escolhido ou None se cancelar.
    """
    campos = {
        "1": "isbn",
        "2": "titulo",
        "3": "autor",
        "4": "genero"
    }

    while True:
        print(f"\n--- LOCALIZAR LIVRO PARA {nome_operacao.upper()} ---")
        print("Como deseja localizar o livro?")
        print("1. Por ISBN")
        print("2. Por Título")
        print("3. Por Autor")
        print("4. Por Gênero")
        print("5. Voltar ao menu principal")

        opcao = input("Escolha uma opção (1-5): ").strip()

        if opcao == "5":
            return None

        if opcao not in campos:
            print("Erro: opção inválida.")
            continue

        campo = campos[opcao]

        if campo == "isbn":
            termo = ler_texto_cancelavel("Digite o ISBN (ou parte dele)")
            if termo is None:
                continue
            termo = limpar_isbn(termo).lower()
        else:
            termo = ler_texto_cancelavel(f"Digite parte do {campo}")
            if termo is None:
                continue
            termo = termo.lower()

        encontrados = []
        for livro in acervo:
            if termo in str(livro[campo]).lower():
                encontrados.append(livro)

        if not encontrados:
            print(f"\nNenhum livro encontrado com esse {campo}.")
            if not deseja_continuar("Tentar localizar novamente"):
                return None
            continue

        if len(encontrados) == 1:
            livro = encontrados[0]
            disp = livro["quantidade_total"] - livro["emprestados"]
            print(
                f"\nLivro encontrado: '{livro['titulo']}' ({livro['edicao']}) - "
                f"Autor: {livro['autor']} | Disp: {disp}/{livro['quantidade_total']}"
            )
            confirma = input(f"Deseja selecionar este livro? (S/N): ").strip().upper()
            if confirma == "S":
                return livro
            if not deseja_continuar("Buscar outro livro"):
                return None
            continue

        print(f"\n{len(encontrados)} livros encontrados:")
        print("-" * 70)
        for indice, livro in enumerate(encontrados, start=1):
            disp = livro["quantidade_total"] - livro["emprestados"]
            print(
                f"{indice}. {livro['titulo']} ({livro['edicao']}) | "
                f"Autor: {livro['autor']} | Disp: {disp}/{livro['quantidade_total']}"
            )
        print("0. Cancelar e escolher outro filtro")
        print("-" * 70)

        while True:
            escolha = input(f"Digite o número do livro (1-{len(encontrados)}) ou '0': ").strip()
            if escolha == "0":
                break
            if escolha.isdigit():
                idx = int(escolha)
                if 1 <= idx <= len(encontrados):
                    return encontrados[idx - 1]
            print(f"Erro: digite um número entre 0 e {len(encontrados)}.")


def exibir_historico_livro(livro):
    """Exibe o histórico de empréstimos e devoluções registrado para o livro."""
    historico = livro.get("historico", [])
    print("\n" + "=" * 55)
    print(f"HISTÓRICO DE EMPRÉSTIMOS — {livro['titulo']} ({livro['edicao']})")
    print("=" * 55)
    if not historico:
        print("Nenhum registro de empréstimo ou devolução para este livro.")
    else:
        for indice, registro in enumerate(historico, start=1):
            if registro["data_devolucao"]:
                situacao = f"Devolvido em {registro['data_devolucao']}"
            else:
                situacao = "EM ABERTO (Com o leitor)"
            print(f"{indice}. Leitor: {registro['leitor']} | Retirado em: {registro['data_emprestimo']} | {situacao}")
    print("=" * 55)


# ---------------------------------------------------------------------
# 1. CADASTRAR LIVRO
# ---------------------------------------------------------------------

def cadastrar_livro(acervo):
    while True:
        print("\n--- CADASTRAR NOVO LIVRO (Passo a Passo) ---")
        print("Dica: digite '0' em qualquer etapa para cancelar e voltar ao menu.\n")

        isbn = ler_isbn_unico_cancelavel(acervo)
        if isbn is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        titulo = ler_texto_cancelavel("2/8 - Título")
        if titulo is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        autor = ler_texto_cancelavel("3/8 - Autor")
        if autor is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        genero = ler_texto_cancelavel("4/8 - Gênero")
        if genero is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        ano_atual = datetime.now().year
        ano = ler_inteiro_cancelavel(f"5/8 - Ano de publicação (1 a {ano_atual})", minimo=1, maximo=ano_atual)
        if ano is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        edicao = ler_texto_cancelavel("6/8 - Edição (ex: 1ª Edição)")
        if edicao is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        qtd_total = ler_inteiro_cancelavel("7/8 - Quantidade de exemplares", minimo=1)
        if qtd_total is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        emprestados = ler_inteiro_cancelavel(
            f"8/8 - Quantos já estão emprestados (0 a {qtd_total})",
            minimo=0,
            maximo=qtd_total,
            permitir_zero_valor=True
        )
        if emprestados is None:
            print("\nCadastro cancelado. Voltando ao menu principal...")
            return

        novo_livro = {
            "isbn": isbn,
            "titulo": titulo,
            "autor": autor,
            "genero": genero,
            "ano": ano,
            "edicao": edicao,
            "quantidade_total": qtd_total,
            "emprestados": emprestados,
            "status": ""
        }
        atualizar_status_livro(novo_livro)

        print("\n" + "=" * 45)
        print("RESUMO DO CADASTRO:")
        print(f"ISBN       : {novo_livro['isbn']}")
        print(f"Título     : {novo_livro['titulo']}")
        print(f"Autor      : {novo_livro['autor']}")
        print(f"Gênero     : {novo_livro['genero']}")
        print(f"Ano/Edição : {novo_livro['ano']} - {novo_livro['edicao']}")
        print(f"Exemplares : {novo_livro['quantidade_total']} total ({novo_livro['emprestados']} emprestado(s))")
        print(f"Status     : {novo_livro['status']}")
        print("=" * 45)

        confirmar = input("Confirmar e salvar este livro? (S/N): ").strip().upper()
        if confirmar == "S":
            acervo.append(novo_livro)
            salvar_dados(acervo)
            print(f"\nSucesso! Livro '{titulo}' salvo no acervo.")
        else:
            print("\nCadastro descartado.")

        if not deseja_continuar("Cadastrar outro livro"):
            return


# ---------------------------------------------------------------------
# 2. LISTAR LIVROS
# ---------------------------------------------------------------------

def listar_livros(acervo):
    if not acervo:
        print("\n--- ACERVO DA BIBLIOTECA ---")
        print("O acervo está vazio.")
        input("Pressione Enter para voltar ao menu principal...")
        return

    acervo_ordenado = sorted(acervo, key=obter_titulo_ordenacao)

    while True:
        print(f"\n--- ACERVO DA BIBLIOTECA ({len(acervo_ordenado)} títulos) ---")
        print("1. Visualização Resumida")
        print("2. Visualização Completa")
        print("3. Voltar ao menu principal")
        modo = input("Escolha uma opção (1-3): ").strip()

        if modo == "1":
            print(f"\n{'ISBN':<15} | {'TÍTULO':<36} | {'DISP/TOT':<8} | {'STATUS':<12}")
            print("-" * 80)
            for livro in acervo_ordenado:
                disp = livro["quantidade_total"] - livro["emprestados"]
                estoque_str = f"{disp}/{livro['quantidade_total']}"
                print(
                    f"{livro['isbn']:<15} | "
                    f"{livro['titulo']:<36} | "
                    f"{estoque_str:<8} | "
                    f"{livro['status']:<12}"
                )
        elif modo == "2":
            for livro in acervo_ordenado:
                disp = livro["quantidade_total"] - livro["emprestados"]
                print("\n" + "-" * 50)
                print(f"ISBN:        {livro['isbn']}")
                print(f"Título:      {livro['titulo']}")
                print(f"Autor:       {livro['autor']}")
                print(f"Gênero:      {livro['genero']}")
                print(f"Ano:         {livro['ano']}")
                print(f"Edição:      {livro['edicao']}")
                print(f"Exemplares:  {livro['quantidade_total']} total | {disp} disponível(is) | {livro['emprestados']} emprestado(s)")
                print(f"Status:      {livro['status']}")
            print("-" * 50)
        elif modo == "3":
            return
        else:
            print("Erro: opção inválida.")
            continue

        if not deseja_continuar("Visualizar novamente em outro formato"):
            return


# ---------------------------------------------------------------------
# 3. BUSCAR LIVROS
# ---------------------------------------------------------------------

def buscar_livros(acervo):
    if not acervo:
        print("\n--- BUSCAR LIVROS ---")
        print("O acervo está vazio.")
        input("Pressione Enter para voltar ao menu principal...")
        return

    campos = {
        "1": "isbn",
        "2": "titulo",
        "3": "autor",
        "4": "genero",
        "5": "edicao",
        "6": "status"
    }

    while True:
        print("\n--- BUSCAR LIVROS ---")
        print("1. ISBN")
        print("2. Título")
        print("3. Autor")
        print("4. Gênero")
        print("5. Edição")
        print("6. Status (Disponível / Emprestado)")
        print("7. Voltar ao menu principal")
        opcao = input("Buscar por (1-7): ").strip()

        if opcao == "7":
            return

        if opcao not in campos:
            print("Erro: opção inválida.")
            continue

        campo = campos[opcao]

        if campo == "status":
            print("\n1. Disponível\n2. Emprestado\n0. Cancelar")
            st = input("Escolha (0-2): ").strip()
            if st == "0":
                continue
            elif st == "1":
                termo = "disponível"
            elif st == "2":
                termo = "emprestado"
            else:
                print("Erro: opção inválida.")
                continue
        elif campo == "isbn":
            entrada = ler_texto_cancelavel("Digite o ISBN (ou parte dele)")
            if entrada is None:
                continue
            termo = limpar_isbn(entrada).lower()
        else:
            entrada = ler_texto_cancelavel(f"Digite o valor para buscar em {campo}")
            if entrada is None:
                continue
            termo = entrada.lower()

        encontrados = []
        for livro in acervo:
            if termo in str(livro[campo]).lower():
                encontrados.append(livro)

        if not encontrados:
            print("\nNenhum livro encontrado.")
        else:
            print(f"\n{len(encontrados)} título(s) encontrado(s):")
            for livro in encontrados:
                disp = livro["quantidade_total"] - livro["emprestados"]
                print("-" * 60)
                print(
                    f"ISBN: {livro['isbn']} | Título: {livro['titulo']} ({livro['edicao']}) | "
                    f"Disponíveis: {disp}/{livro['quantidade_total']} | Status: {livro['status']}"
                )

        if not deseja_continuar("Realizar outra busca"):
            return


# ---------------------------------------------------------------------
# 4. EDITAR LIVRO
# ---------------------------------------------------------------------

def editar_livro(acervo):
    if not acervo:
        print("\n--- EDITAR LIVRO ---")
        print("O acervo está vazio.")
        input("Pressione Enter para voltar ao menu principal...")
        return

    while True:
        livro = selecionar_livro_para_operacao(acervo, "editar")
        if livro is None:
            return

        while True:
            disp = livro["quantidade_total"] - livro["emprestados"]
            print(f"\nEditando: {livro['titulo']} (ISBN: {livro['isbn']})")
            print(f"1. Título           : {livro['titulo']}")
            print(f"2. Autor            : {livro['autor']}")
            print(f"3. Gênero           : {livro['genero']}")
            print(f"4. Ano              : {livro['ano']}")
            print(f"5. Edição           : {livro['edicao']}")
            print(f"6. Quantidade Total : {livro['quantidade_total']}")
            print(f"7. Emprestados      : {livro['emprestados']} (Disponíveis: {disp} | Status: {livro['status']})")
            print("8. Concluir edição deste livro")

            campo = input("\nQual campo deseja editar? (1-8): ").strip()

            if campo == "8":
                break
            elif campo == "1":
                chave = "titulo"
                novo_valor = ler_texto_cancelavel("Novo título")
            elif campo == "2":
                chave = "autor"
                novo_valor = ler_texto_cancelavel("Novo autor")
            elif campo == "3":
                chave = "genero"
                novo_valor = ler_texto_cancelavel("Novo gênero")
            elif campo == "4":
                chave = "ano"
                novo_valor = ler_inteiro_cancelavel("Novo ano", minimo=1, maximo=datetime.now().year)
            elif campo == "5":
                chave = "edicao"
                novo_valor = ler_texto_cancelavel("Nova edição")
            elif campo == "6":
                chave = "quantidade_total"
                minimo_permitido = max(1, livro["emprestados"])
                novo_valor = ler_inteiro_cancelavel(
                    f"Nova quantidade total (mínimo {minimo_permitido})",
                    minimo=minimo_permitido
                )
            elif campo == "7":
                chave = "emprestados"
                novo_valor = ler_inteiro_cancelavel(
                    f"Quantidade emprestada (0 a {livro['quantidade_total']})",
                    minimo=0,
                    maximo=livro["quantidade_total"],
                    permitir_zero_valor=True
                )
            else:
                print("Erro: opção inválida.")
                continue

            if novo_valor is None:
                print("Edição deste campo cancelada.")
                continue

            print(f"\nAtualmente  : {livro[chave]}")
            print(f"Nova versão : {novo_valor}")

            confirmar = input("\nConfirmar alteração? (S/N): ").strip().upper()
            if confirmar == "S":
                livro[chave] = novo_valor
                atualizar_status_livro(livro)
                salvar_dados(acervo)
                print(f"Atualizado com sucesso! Status atual: {livro['status']}.")
            else:
                print("Alteração cancelada.")

            if not deseja_continuar("Editar outro campo deste mesmo livro"):
                break

        if not deseja_continuar("Selecionar outro livro para editar"):
            return


# ---------------------------------------------------------------------
# 5. REGISTRAR EMPRÉSTIMO / DEVOLUÇÃO (OPERAÇÃO RÁPIDA)
# ---------------------------------------------------------------------

def movimentar_emprestimo(acervo):
    if not acervo:
        print("\n--- EMPRÉSTIMO / DEVOLUÇÃO ---")
        print("O acervo está vazio.")
        input("Pressione Enter para voltar ao menu principal...")
        return

    while True:
        livro = selecionar_livro_para_operacao(acervo, "empréstimo ou devolução")
        if livro is None:
            return

        if "historico" not in livro:
            livro["historico"] = []

        disp = livro["quantidade_total"] - livro["emprestados"]
        emprestimos_ativos = [r for r in livro["historico"] if r["data_devolucao"] is None]

        print("\n" + "=" * 50)
        print(f"Livro       : {livro['titulo']} ({livro['edicao']})")
        print(f"Total       : {livro['quantidade_total']} exemplar(es)")
        print(f"Disponíveis : {disp} | Emprestados: {livro['emprestados']}")
        print(f"Status      : {livro['status']}")
        if emprestimos_ativos:
            print("Com quem está:")
            for reg in emprestimos_ativos:
                print(f"  - {reg['leitor']} (desde {reg['data_emprestimo']})")
        print("=" * 50)
        print("1. Registrar Empréstimo (-1 disponível)")
        print("2. Registrar Devolução (+1 disponível)")
        print("3. Cancelar e voltar")

        acao = input("Escolha uma opção (1-3): ").strip()

        if acao == "1":
            if disp <= 0:
                print("\nErro: não há exemplares disponíveis deste livro para emprestar no momento.")
            else:
                nome_leitor = ler_texto_cancelavel("Nome de quem pegou o livro emprestado")
                if nome_leitor is None:
                    print("\nEmpréstimo cancelado.")
                else:
                    data_agora = datetime.now().strftime("%d/%m/%Y %H:%M")
                    livro["emprestados"] += 1
                    livro["historico"].append({
                        "leitor": nome_leitor,
                        "data_emprestimo": data_agora,
                        "data_devolucao": None
                    })
                    atualizar_status_livro(livro)
                    salvar_dados(acervo)
                    novo_disp = livro["quantidade_total"] - livro["emprestados"]
                    print(
                        f"\nEmpréstimo registrado para '{nome_leitor}'! "
                        f"Disponíveis agora: {novo_disp}/{livro['quantidade_total']} | "
                        f"Status: {livro['status']}."
                    )

        elif acao == "2":
            if livro["emprestados"] <= 0:
                print("\nErro: todos os exemplares deste livro já constam na biblioteca (0 emprestados).")
            else:
                data_agora = datetime.now().strftime("%d/%m/%Y %H:%M")
                if emprestimos_ativos:
                    print("\nQuem está devolvendo o livro?")
                    for idx, reg in enumerate(emprestimos_ativos, start=1):
                        print(f"{idx}. {reg['leitor']} (retirado em {reg['data_emprestimo']})")
                    print("0. Cancelar")

                    while True:
                        esc = input(f"Escolha (0-{len(emprestimos_ativos)}): ").strip()
                        if esc == "0":
                            print("\nDevolução cancelada.")
                            break
                        if esc.isdigit() and 1 <= int(esc) <= len(emprestimos_ativos):
                            registro = emprestimos_ativos[int(esc) - 1]
                            registro["data_devolucao"] = data_agora
                            livro["emprestados"] -= 1
                            atualizar_status_livro(livro)
                            salvar_dados(acervo)
                            novo_disp = livro["quantidade_total"] - livro["emprestados"]
                            print(
                                f"\nDevolução de '{registro['leitor']}' registrada! "
                                f"Disponíveis agora: {novo_disp}/{livro['quantidade_total']} | "
                                f"Status: {livro['status']}."
                            )
                            break
                        print("Erro: opção inválida.")
                else:
                    livro["emprestados"] -= 1
                    atualizar_status_livro(livro)
                    salvar_dados(acervo)
                    novo_disp = livro["quantidade_total"] - livro["emprestados"]
                    print(
                        f"\nDevolução registrada! Disponíveis agora: {novo_disp}/{livro['quantidade_total']} | "
                        f"Status: {livro['status']}."
                    )

        elif acao == "3":
            print("\nOperação cancelada.")
        else:
            print("\nErro: opção inválida.")

        if not deseja_continuar("Registrar outro empréstimo ou devolução"):
            return


# ---------------------------------------------------------------------
# 6. HISTÓRICO DO LIVRO
# ---------------------------------------------------------------------

def consultar_historico(acervo):
    if not acervo:
        print("\n--- HISTÓRICO DO LIVRO ---")
        print("O acervo está vazio.")
        input("Pressione Enter para voltar ao menu principal...")
        return

    while True:
        livro = selecionar_livro_para_operacao(acervo, "histórico")
        if livro is None:
            return

        while True:
            confirmar = input(f"\nGostaria do histórico de '{livro['titulo']}'? (S/N): ").strip().upper()
            if confirmar == "S":
                exibir_historico_livro(livro)
                break
            elif confirmar == "N":
                print("\nConsulta de histórico cancelada.")
                break
            print("Erro: digite S para sim ou N para não.")

        if not deseja_continuar("Escolher outro livro para ver histórico"):
            return


# ---------------------------------------------------------------------
# 7. REMOVER LIVRO
# ---------------------------------------------------------------------

def remover_livro(acervo):
    while True:
        if not acervo:
            print("\n--- REMOVER LIVRO ---")
            print("O acervo está vazio.")
            input("Pressione Enter para voltar ao menu principal...")
            return

        livro = selecionar_livro_para_operacao(acervo, "remover")
        if livro is None:
            return

        print("\nLivro selecionado para exclusão:")
        print(f"ISBN       : {livro['isbn']}")
        print(f"Título     : {livro['titulo']}")
        print(f"Edição     : {livro['edicao']}")
        print(f"Autor      : {livro['autor']}")
        print(f"Exemplares : {livro['quantidade_total']} total ({livro['emprestados']} emprestado(s))")

        confirmar = input("\nTem certeza que deseja remover este título definitivamente? (S/N): ").strip().upper()
        if confirmar == "S":
            acervo.remove(livro)
            salvar_dados(acervo)
            print("Livro removido com sucesso.")
        else:
            print("Operação cancelada.")

        if not acervo:
            print("\nTodos os livros foram removidos. Voltando ao menu principal...")
            return

        if not deseja_continuar("Remover outro livro"):
            return


# ---------------------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------------------

def exibir_menu():
    print("\n" + "=" * 48)
    print("   SISTEMA DE GERENCIAMENTO DE BIBLIOTECA ABS ")
    print("=" * 48)
    print("1. Cadastrar novo livro")
    print("2. Listar livros")
    print("3. Buscar livro")
    print("4. Editar livro")
    print("5. Registrar empréstimo / devolução")
    print("6. Histórico do livro")
    print("7. Remover livro")
    print("8. Sair")
    print("-" * 48)


# ---------------------------------------------------------------------
# FUNÇÃO PRINCIPAL
# ---------------------------------------------------------------------

def main():
    acervo = carregar_dados()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-8): ").strip()

        if opcao == "1":
            cadastrar_livro(acervo)
        elif opcao == "2":
            listar_livros(acervo)
        elif opcao == "3":
            buscar_livros(acervo)
        elif opcao == "4":
            editar_livro(acervo)
        elif opcao == "5":
            movimentar_emprestimo(acervo)
        elif opcao == "6":
            consultar_historico(acervo)
        elif opcao == "7":
            remover_livro(acervo)
        elif opcao == "8":
            print(
                "\nEncerrando o sistema..."
                "\nDados salvos em 'biblioteca_estoque_v2.json'."
                "\nAté logo!"
            )
            break
        else:
            print("\nErro: escolha uma opção entre 1 e 8.")


# ---------------------------------------------------------------------
# INÍCIO DO PROGRAMA
# ---------------------------------------------------------------------

if __name__ == "__main__":
    main()
