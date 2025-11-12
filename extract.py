import pandas as pd
df = pd.read_csv('users.csv')
user_ids = df['UserID'].tolist()
print(user_ids)

