from behave import given, when, then

livros = []

@given('que o vendedor acessa a página de cadastro de livros')
def step_pagina_cadastro(context):
    context.dados = {}

@when('ele preenche os dados corretamente')
def step_preenche_dados(context):
    context.dados = {
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis",
        "preco": 39.90,
        "genero": "Romance",
        "descricao": "Clássico da literatura brasileira"
    }

@when('clica em "Cadastrar"')
def step_cadastrar(context):
    livro = context.dados
    if livro["preco"] > 0:
        livros.append(livro)
        context.mensagem = "Livro cadastrado com sucesso"
    else:
        context.mensagem = "Preço inválido"

@then('o sistema exibe a mensagem "Livro cadastrado com sucesso"')
def step_verifica_mensagem(context):
    assert context.mensagem == "Livro cadastrado com sucesso"
