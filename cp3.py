temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]

media_sala1 = ((temperaturas[0][0] + temperaturas[0][1] + temperaturas[0][2] + temperaturas[0][3]) / 4)
print(media_sala1)

media_sala2 = ((temperaturas[1][0] + temperaturas[1][1] + temperaturas[1][2] + temperaturas[1][3]) / 4)
print(media_sala2)

media_sala3 = ((temperaturas[2][0] + temperaturas[2][1] + temperaturas[2][2] + temperaturas[2][3]) / 4)
print(media_sala3)

media_sala4 = ((temperaturas[3][0] + temperaturas[3][1] + temperaturas[3][2] + temperaturas[3][3]) / 4)
print(media_sala4)

for i in range(len(temperaturas)):
    for j in range(len(temperaturas[i])):
        if (temperaturas[i][j]) > 33:
            print(temperaturas[i][j])

# Não conseguimos calcular as médias como achamos que você esperava, mas deu certo até lá
# Conseguimos encontrar as temperaturas maiores que 33 mas não conseguimos realizar a separação informando a quantidade por linhas
# O código está incompleto, passando por essa parte que paramos iríamos realizar os prints e finalizar
