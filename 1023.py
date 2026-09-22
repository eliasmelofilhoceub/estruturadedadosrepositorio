caso = 1

while True:

    n = int(input())

    if n == 0:
        break

    consumo = {}

    total_pessoas = 0
    total_consumo = 0

    for _ in range(n):

        pessoas, quantidade = map(int, input().split())

        total_pessoas += pessoas
        total_consumo += quantidade

        consumo_por_pessoa = quantidade // pessoas

        consumo[consumo_por_pessoa] = consumo.get(
            consumo_por_pessoa, 0
        ) + pessoas

    valores = sorted(consumo.items())

    print(f"Cidade# {caso}:")

    resultado = []

    for consumo_medio, pessoas in valores:
        resultado.append(
            f"{pessoas}-{consumo_medio}"
        )

    print(" ".join(resultado))

    media = total_consumo / total_pessoas

    print(f"Consumo medio: {media:.2f} m3.")

    print()

    caso += 1