import requests

usuario = input("Digite o usuário do Github: ")
url = f"https://api.github.com/users/{usuario}"
resposta = requests.get(url)
if resposta .status_code == 200:

    dados = resposta.json
    print("Nome:", dados["name"])
    print("Seguidores:", dados["followers"])
    print("Repositórios públicos:", dados["public_repos"])

else:

    print("Usuário não encontrado!")