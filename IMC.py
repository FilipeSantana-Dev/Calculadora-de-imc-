import openai
import json
from datetime import datetime

# -----------------------------
# Configuração inicial
# -----------------------------
def load_config():
    try:
        with open('config.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"openai_api_key": "sua-chave-api-aqui"}

config = load_config()
openai.api_key = config['openai_api_key']

# -----------------------------
# Cálculo do IMC
# -----------------------------
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

# -----------------------------
# Classificação do IMC
# -----------------------------
def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= bmi < 25:
        return "Peso normal"
    elif 25 <= bmi < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"

# -----------------------------
# Gerar recomendações com ChatGPT
# -----------------------------
def get_health_recommendations(bmi, category, age):
    prompt = f"""
Com base nestas informações:
- IMC: {bmi:.1f} ({category})
- Idade: {age} anos

Por favor, forneça:
1. Um plano de atividades físicas (frequência, intensidade, tipos de exercícios)
2. Recomendações nutricionais (alimentos para incluir/reduzir)
3. Hábitos saudáveis específicos
4. Possíveis riscos à saúde associados a este IMC

Formate a resposta em tópicos claros com até 8 itens no total.
"""

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Você é um assistente de saúde especializado em nutrição e fitness."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=500
    )

    # CORREÇÃO: acessar o conteúdo da resposta corretamente
    return response['choices'][0]['message']['content']

# -----------------------------
# Interface principal
# -----------------------------
def main():
    print("\n" + "="*50)
    print(" CALCULADORA DE IMC INTELIGENTE ".center(50, "="))
    print("="*50 + "\n")

    try:
        # Inputs do usuário
        age = int(input("Por favor, insira sua idade (anos): "))
        weight = float(input("Por favor, insira seu peso (kg): "))
        height = float(input("Por favor, insira sua altura (metros, ex: 1.70): "))

        # Cálculo do IMC
        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)

        print(f"\nSeu IMC: {bmi:.1f} - {category}")

        print("\nGerando recomendações personalizadas...\n")
        recommendations = get_health_recommendations(bmi, category, age)
        
        print("="*50)
        print(" RECOMENDAÇÕES ".center(50, "="))
        print("="*50 + "\n")
        print(recommendations)

        # Registrar resultados
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("historico_imc.txt", "a") as f:
            f.write(f"[{timestamp}] IMC: {bmi:.1f} - {category}\n")

    except ValueError:
        print("\nErro: Por favor, insira valores numéricos válidos.")
    except Exception as e:
        print(f"\nErro ao acessar a API: {e}")

# -----------------------------
# Execução
# -----------------------------
if __name__ == "__main__":
    print("Antes de começar, certifique-se de:")
    print("- Ter uma chave API da OpenAI em config.json")
    print("- Ter instalado o pacote openai (pip install openai)")
    print("\n")
    
    main()
