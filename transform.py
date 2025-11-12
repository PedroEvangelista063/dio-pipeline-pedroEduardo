import json
import random

# Lista de mensagens motivacionais pré-definidas (para evitar dependência de APIs)
motivational_messages = [
    "Continue estudando com dedicação, {name}! Seu esforço vai te levar longe.",
    "Você é capaz de conquistar grandes coisas, {name}. Foque nos seus objetivos!",
    "Cada dia de aprendizado é um passo para o sucesso, {name}. Parabéns pela persistência!",
    "Mantenha o entusiasmo nos estudos, {name}. O conhecimento é o seu maior aliado.",
    "Acredite no seu potencial, {name}! Grandes realizações começam com pequenos passos.",
    "Você está progredindo maravilhosamente, {name}. Continue assim e colha os frutos!",
    "Estudar abre portas incríveis, {name}. Seu futuro brilhante te espera.",
    "Seja resiliente nos desafios, {name}. Cada erro é uma lição valiosa.",
    "Orgulho do seu compromisso com os estudos, {name}! Você inspira os outros.",
    "Sonhe alto e estude com paixão, {name}. O sucesso é inevitável."
]

# Carrega os usuários do arquivo JSON gerado na extração
with open('users.json', 'r') as f:
    users = json.load(f)

# Para cada aluno (user), gera uma mensagem motivacional aleatória e distinta
used_messages = set()  # Para garantir distinção, evita repetições se houver poucas mensagens
for user in users:
    # Inicializa 'news' se não existir
    if 'news' not in user:
        user['news'] = []
    
    # Escolhe uma mensagem aleatória não usada ainda (ou repete se acabarem)
    available_messages = [msg for msg in motivational_messages if msg not in used_messages]
    if not available_messages:
        available_messages = motivational_messages  # Reinicia se acabarem as únicas
    
    message_template = random.choice(available_messages)
    used_messages.add(message_template)
    
    # Personaliza com o nome do aluno
    news = message_template.format(name=user['Name'])
    
    # Imprime para verificação
    print(news)
    
    # Adiciona ao 'news' do user (ajustado para contexto escolar)
    user['news'].append({
        "icon": "https://example.com/icons/motivation.svg",  # Use um ícone genérico ou personalize
        "description": news
    })

# Salva os usuários transformados em um novo arquivo JSON
with open('transformed_users.json', 'w') as f:
    json.dump(users, f, indent=2)

# Opcional: imprime o JSON final para verificação
print(json.dumps(users, indent=2))