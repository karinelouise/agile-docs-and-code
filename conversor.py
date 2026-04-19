# conversor.py

# Taxas de conversão pré-definidas (Base: 1 USD)
TAXAS = {
    'USD': 1.0,
    'BRL': 5.0,  # 1 USD = 5.0 BRL
    'EUR': 0.9   # 1 USD = 0.9 EUR
}

def converter_moeda(valor, origem, destino):
    """
    Converte um valor de uma moeda de origem para uma moeda de destino.
    """
    # Validações baseadas nos critérios de aceitação
    if origem not in TAXAS or destino not in TAXAS:
        raise ValueError("Moeda não suportada. Use USD, BRL ou EUR.")
    
    if type(valor) not in [int, float] or valor < 0:
        raise ValueError("O valor deve ser um número positivo.")

    # Converte a origem para a base (USD) e depois para o destino
    valor_usd = valor / TAXAS[origem]
    valor_destino = valor_usd * TAXAS[destino]
    
    # Arredonda para 2 casas decimais
    return round(valor_destino, 2)

if __name__ == "__main__":
    print("--- Conversor de Moedas Simples ---")
    try:
        val = float(input("Digite o valor: "))
        orig = input("Moeda de origem (USD, BRL, EUR): ").upper()
        dest = input("Moeda de destino (USD, BRL, EUR): ").upper()
        
        resultado = converter_moeda(val, orig, dest)
        print(f"Resultado: {resultado} {dest}")
    except ValueError as e:
        print(f"Erro: {e}")