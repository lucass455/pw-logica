import pygame


pygame.init()


largura = 1366
altura = 920


tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Jumper Ghost")

relogio = pygame.time.Clock()


fundo = (160, 155, 155)
azul = (60, 60, 255)
preto = (0, 0, 0)


tamanho_pixel = 10




fantasma = [
    "0000000111111111110000000",
    "0000001000000000001000000",
    "0000001000000000001000000",
    "0000010000000000000100000",
    "0000010000000000000100000",
    "0000100001100011000010000",
    "0000100001100011000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100000000000000010000",
    "0000100010001000100010000",
    "0000010101010101010100000",
    "0000001000100010001000000",
    "0000000000000000000000000"
]

altura_fantasma = len(fantasma) * tamanho_pixel


inicio_x = 550
inicio_y = 325


rodando = True
while rodando:
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False


    tela.fill((fundo))


    for linha in range(len(fantasma)):
        for coluna in range(len(fantasma[linha])):
           
            if fantasma[linha][coluna] == "1":
                x = coluna * tamanho_pixel + inicio_x
                y = linha * tamanho_pixel + inicio_y


                pygame.draw.rect(
                    tela, azul, (x, y, tamanho_pixel, tamanho_pixel)
                )


    pygame.display.update()


pygame.quit()

