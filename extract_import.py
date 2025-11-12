import pandas as pd
import json

# Lê o CSV
df = pd.read_csv('users.csv')

# Converte o DataFrame para uma lista de dicionários (cada linha vira um dict)
users = df.to_dict(orient='records')

# Salva como arquivo JSON
with open('users.json', 'w') as f:
    json.dump(users, f, indent=2)

# Opcional: imprime para verificação
print(json.dumps(users, indent=2))