def merge_sort(vetor):

    if len(vetor) <= 1:
        return vetor, 0

    meio = len(vetor) // 2

    esquerda, inv_esquerda = merge_sort(vetor[:meio])
    direita, inv_direita = merge_sort(vetor[meio:])

    resultado = []

    i = 0
    j = 0

    inversoes = inv_esquerda + inv_direita

    while i < len(esquerda) and j < len(direita):

        if esquerda[i] <= direita[j]:

            resultado.append(esquerda[i])
            i += 1

        else:

            resultado.append(direita[j])

            # Todos os elementos restantes
            # da esquerda são maiores
            inversoes += len(esquerda) - i

            j += 1

    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])

    return resultado, inversoes


while True:

    n = int(input())

    if n == 0:
        break

    vetor = list(map(int, input().split()))

    _, inversoes = merge_sort(vetor)

    if inversoes % 2 == 0:
        print("Carlos")
    else:
        print("Marcelo")