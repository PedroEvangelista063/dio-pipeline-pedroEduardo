import json

def update_user(user):
    # Simula o update salvando cada usuário em um arquivo JSON individual (sem API externa)
    file_name = f"user_{user['UserID']}.json"
    with open(file_name, 'w') as f:
        json.dump(user, f, indent=2)
    return True  # Sempre retorna True para simular sucesso

# Carrega os usuários transformados do arquivo JSON
with open('transformed_users.json', 'r') as f:
    users = json.load(f)

for user in users:
    success = update_user(user)
    print(f"User {user['Name']} updated? {success}")