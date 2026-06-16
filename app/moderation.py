import requests

def verificar_mensagem():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    return response.status_code