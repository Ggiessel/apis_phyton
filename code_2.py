import requests

cep = input("Digite seu CPF: ")

url = f"https://viacep.com.br/ws/{cep}/json/"
resposta = requests.get(url)

dados = resposta.json()

if "erro" not in dados:
    print(f"Rua: {dados['logradouro']}")
    print(f"Bairro: {dados['bairro']}")
    print(f"Cidade: {dados['localidade']}")
    print(f"Estado: {dados['uf']}")

else:
    print("CEP não encontrado")