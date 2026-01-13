import pandas as pd
from openai import OpenAI

client = OpenAI(api_key="SUA CHAVE DA API...")

# carrega o arquivo CSV
df = pd.read_csv("sw-001.csv", encoding="latin1")

# função que conecta com a API

def generate_ai_news(nome):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Você é um especialista em marketing bancário."
            },
            {
                "role": "user",
                "content": f"Crie uma mensagem sem emoji para {nome} sobre a importância dos investimentos bancários (máx 100 caracteres)."
            }
        ],
        max_tokens=60
    )

    return response.choices[0].message.content.strip()

# processa as mensagens 
for index, row in df.iterrows():
    nome = row["nome"]

    mensagem = generate_ai_news(nome)

    df.at[index, "message"] = mensagem

    print(f"{nome} -> {mensagem}")

# salva a mensagem no aquivo
df.to_csv("sw-001.csv", index=False, encoding="latin1")

# mostra o arquivo atualizado
print("\nAbaixo, confira a mensagem gerada pela API:\n")

df = pd.read_csv("sw-001.csv", encoding="latin1")
for _, row in df.iterrows():
    print(f"{row['id']} | {row['nome']} -> {row['message']}")

print("\nArquivo sw-001.csv atualizado com sucesso.")