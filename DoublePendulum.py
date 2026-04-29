import pygame
import math

pygame.init()
pygame.font.init()
LARGURA, ALTURA = 1220, 2712
ecra = pygame.display.set_mode((LARGURA, ALTURA))
relogio = pygame.time.Clock()
DebugText = pygame.font.SysFont('Arial', 30)
    
# Configuração do rasto (transparência)
surface_trail = pygame.Surface((LARGURA, ALTURA))
surface_trail.set_alpha(15) 
surface_trail.fill((0, 0, 0))

# Variáveis Físicas
line1, line2 = 300, 300
mass1, mass2 = 40, 40
grav = 5000
degree1 = 190
degree2 = 190
ang1, ang2 = math.radians(degree1), math.radians(degree2)
angVel1, angVel2 = 0, 0
origin = (int(LARGURA / 2), int(ALTURA / 4))

executando = True
while executando:
    time_ms = relogio.tick(99999999) 
    timeInt = time_ms / 1000.0
    subTime = timeInt / 10
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT or evento.type == pygame.MOUSEBUTTONDOWN:
            executando = False

    # Fórmulas de Aceleração Angular (Pêndulo Duplo)
    for i in range(10):
        Num1 = -grav *(2*mass1 + mass2)* math.sin(ang1) - mass2*grav*math.sin(ang1-2*ang2)-2*math.sin(ang1-ang2)*mass2*(math.pow(angVel2,2)*line2+math.pow(angVel1,2)*line1*math.cos(ang1-ang2))
        Den1 = line1 * (2*mass1+mass2-mass2*math.cos(2*ang1-2*ang2))
        angAcel1 = Num1 / Den1
        
        Num2 = 2* math.sin(ang1-ang2)*(math.pow(angVel1,2)*line1*(mass1+mass2)+grav *(mass1+mass2)*math.cos(ang1)+math.pow(angVel2,2)*line2*mass2*math.cos(ang1-ang2))
        Den2 = line2 * (2*mass1+mass2-mass2 * math.cos(2*ang1-2*ang2))
        angAcel2 = Num2 / Den2
        
      #  angaVel1=angVel1*0.9998
      #angVel2=angVel2*0.9998
        # Integração de movimento
        angVel1 += angAcel1 * subTime
        angVel2 += angAcel2 * subTime
        ang1 += angVel1 * subTime
        ang2 += angVel2 * subTime

    # Conversão para coordenadas cartesianas
    X1 = line1 * math.sin(ang1) + origin[0]
    Y1 = line1 * math.cos(ang1) + origin[1]
    X2 = X1 + line2 * math.sin(ang2)
    Y2 = Y1 + line2 * math.cos(ang2)

    # Renderização
    ecra.blit(surface_trail, (0, 0))
    
    pygame.draw.line(ecra, (200, 200, 200), origin, (int(X1), int(Y1)), 4)
    pygame.draw.line(ecra, (200, 200, 200), (int(X1), int(Y1)), (int(X2), int(Y2)), 4)
    
    pygame.draw.circle(ecra, (255, 0, 0), (int(X1), int(Y1)), 45)
    pygame.draw.circle(ecra, (0, 0, 255), (int(X2), int(Y2)), 45)

    pygame.display.flip()

pygame.quit()