def calcular_consumo():
    print("="*30)
    print(" CALCULADORA DE ENERGIA ")
    print("="*30)

    # Coleta de dados
    aparelho = input("Nome do aparelho (ex: Geladeira): ")
    potencia = float(input(f"Potência do(a) {aparelho} em Watts (W): "))
    horas_dia = float(input(f"Quantas horas por dia o(a) {aparelho} fica ligado(a)? "))

    # Cálculos
    # Fórmula: (Potência * Horas * Dias do mês) / 1000
    consumo_mensal = (potencia * horas_dia * 30) / 1000
    
    # Custo estimado (baseado em R$ 0,75 por kWh)
    custo_estimado = consumo_mensal * 0.75

    # Exibição dos resultados
    print("\n" + "-"*30)
    print(f"Aparelho: {aparelho}")
    print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
    print(f"Custo mensal estimado: R$ {custo_estimado:.2f}")
    print("-"*30)

if __name__ == "__main__":
    calcular_consumo()