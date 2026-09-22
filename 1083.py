while True:

    B, N = map(int, input().split())

    if B == 0 and N == 0:
        break

    reservas = list(map(int, input().split()))

    for _ in range(N):

        A, C, V = map(int, input().split())

        reservas[A - 1] -= V
        reservas[C - 1] += V

    print(*reservas)