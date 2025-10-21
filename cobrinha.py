import pygame
from pygame.locals import *
import random
import time

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
POS_INITIAL_X = WINDOW_WIDTH / 2
POS_INITIAL_Y = WINDOW_HEIGHT / 2
BLOCK = 10

pontos = 0
velocidade = 10

pygame.font.init()
fonte = pygame.font.SysFont('Arial', 20, True, True)

# Função para verificar colisão entre dois objetos
def colisao(pos1, pos2):
    return pos1 == pos2

# Função para verificar colisão com as bordas
def check_boundaries(pos):
    if 0 <= pos[0] < WINDOW_HEIGHT and 0 <= pos[1] < WINDOW_WIDTH:
        return False
    else:
        return True

# Função para gerar posição aleatória para a maçã e obstáculos
def gera_posicao_aleatoria(obstaculo_pos):
    x = random.randint(0, WINDOW_WIDTH)
    y = random.randint(0, WINDOW_HEIGHT)

    if (x,y) in obstaculo_pos or (x,y) in cobra_pos:
        return gera_posicao_aleatoria(obstaculo_pos)

    return (x // BLOCK * BLOCK), (y // BLOCK * BLOCK)

# Função para exibir a tela de game over    
def game_over():
    fonte_game_over = pygame.font.SysFont('Arial', 50, True, True)
    mensagem_game_over = 'Game Over! Pontos: ' + str(pontos)
    texto_formatado = fonte_game_over.render(mensagem_game_over, True, (255, 0, 0))
    rect_texto = texto_formatado.get_rect()
    rect_texto.center = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
    window.fill((0, 0, 0))
    window.blit(texto_formatado, rect_texto)
    pygame.display.update()
    pygame.time.delay(3000)
    pygame.quit()
    quit()

# Inicialização do jogo
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Cobrinha")
# Configuração inicial da cobra
cobra_pos = [(POS_INITIAL_X, POS_INITIAL_Y), (POS_INITIAL_X + BLOCK, POS_INITIAL_Y), (POS_INITIAL_X + 2 * BLOCK, POS_INITIAL_Y)]
cobra_surface = pygame.Surface((BLOCK, BLOCK))
cobra_surface.fill((53, 59, 72))
direcao = K_LEFT
# Configuração inicial dos obstáculos e da maçã
obstaculo_pos = []
obstaculo_surface = pygame.Surface((BLOCK, BLOCK))
obstaculo_surface.fill((0, 0, 0))
# Gerar alguns obstáculos iniciais
maca_surface = pygame.Surface((BLOCK, BLOCK))
maca_surface.fill((255, 0, 0))
maca_pos = gera_posicao_aleatoria(obstaculo_pos)
# Loop principal do jogo
while True:
    pygame.time.Clock().tick(velocidade)
    window.fill((68, 189, 50))
# Exibir pontos
    mensagem = f'Pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255))
# Processar eventos
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            quit()
        elif event.type == KEYDOWN:
            if event.key in [K_UP, K_DOWN, K_LEFT, K_RIGHT]:
                if event.key == K_UP and direcao == K_DOWN:
                    continue
                elif event.key == K_DOWN and direcao == K_UP:
                    continue
                elif event.key == K_LEFT and direcao == K_RIGHT:
                    continue
                elif event.key == K_RIGHT and direcao == K_LEFT:
                    continue
                else:
                    direcao = event.key
# Desenhar a maçã
    window.blit(maca_surface, maca_pos)
# Verificar colisão com a maçã
    if colisao(cobra_pos[0], maca_pos):
        cobra_pos.append((-10, -10))
        maca_pos = gera_posicao_aleatoria(obstaculo_pos)
        obstaculo_pos.append(gera_posicao_aleatoria(obstaculo_pos))
        pontos += 1
        if pontos % 5 == 0:
            velocidade += 2
# Desenhar obstáculos e verificar colisões
    for obstaculo in obstaculo_pos:
        if colisao(cobra_pos[0], pos):
            game_over()
        window.blit(obstaculo_surface, obstaculo)
# Desenhar a cobra
    for pos in cobra_pos:
        window.blit(cobra_surface, pos)
# Atualizar a posição da cobra
    for item in range(len(cobra_pos)-1, 0, -1):
        if colisao(cobra_pos[0], cobra_pos[item]):
            game_over()
        cobra_pos[item] = cobra_pos[item - 1]
#  Verificar colisão com as bordas
    if check_boundaries(cobra_pos[0]) == True:
        game_over()
# Mover a cabeça da cobra
    if direcao == K_RIGHT:
        cobra_pos[0] = cobra_pos[0][0] + BLOCK, cobra_pos[0][1] 
    elif direcao == K_LEFT:
        cobra_pos[0] = cobra_pos[0][0] - BLOCK, cobra_pos[0][1]  
    elif direcao == K_UP:
        cobra_pos[0] = cobra_pos[0][0], cobra_pos[0][1] - BLOCK  
    elif direcao == pygame.K_DOWN:
        cobra_pos[0] = cobra_pos[0][0], cobra_pos[0][1] + BLOCK  
# Exibir pontos
    window.blit(texto_formatado, (450, 10))
    pygame.display.update()
