import requests 

headers = { # usuário 18
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI4IiwiZXhwIjoxNzYxODMwMzY4fQ.nvlzQXeZq4sWIqwqe-NP0tTCibUnFQa8MeVk1azMF4g"
}

requisicao = requests.get("http://127.0.0.1:8000/auth/refresh", headers=headers)
print(requisicao)
print(requisicao.json())