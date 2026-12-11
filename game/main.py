import pygame
import math
from game import Game
pygame.init()
hauteur = 720
largeur = 1080

# definir une clock
clock = pygame.time.Clock()
FPS = 60
#créer une seconde classe qui va representer notre jeu



#generer la fenetre de notre jeu
pygame.display.set_caption("Raban the goat")
screen = pygame.display.set_mode((largeur, hauteur))

background = pygame.image.load("/home/aubrac/Bureau/CLUB NSI/PygameAssets-main/bg.jpg") 

#importer charger notre banniere

banner = pygame.image.load("/home/aubrac/Bureau/CLUB NSI/PygameAssets-main/banner.png")
banner = pygame.transform.scale(banner, (500, 500))
banner_rect = banner.get_rect() 
banner_rect.x = math.ceil(screen.get_width() / 4)

#import charger notre bouton pour lancer la partie
play_button = pygame.image.load("/home/aubrac/Bureau/CLUB NSI/PygameAssets-main/button.png")
play_button = pygame.transform.scale(play_button, (400, 150))
play_button_rect = play_button.get_rect()
play_button_rect.x = math.ceil(screen.get_width() / 3.33)               
play_button_rect.y = math.ceil(screen.get_height() / 1.8) 

#charger le jeu
game = Game()

# for i in pv : 


running = True 

#Boucle tant que cette condition est vrai

while running :

    # Appliquer le BG
    screen.blit(background, (0, -200))

    #verifier si notre jeu a commencé ou non
    if game.is_playing :
        #déclencher les instructions de la partie 
        game.update(screen)

    #verifier si notre jeu n'a pas commencé
    else :
        #ajouter mon ecran de bienvenue 
        screen.blit(banner, banner_rect)
        screen.blit(play_button, play_button_rect)

    print(game.player.rect.x)

    #mettre a jour l'écran
    pygame.display.flip()

    # si le joueur ferme cette fenetre
    for event in pygame.event.get() :
        # que l'evenement est fermeture de fenetre
        if event.type == pygame.QUIT : 
            running = False 
            pygame.quit()
            print("Fermeture du Jeu")

        # detecter si un joueur enclenche une touche du clavier 

        elif event.type == pygame.KEYDOWN : 
# quelle touche a été utilisé 
            game.pressed[event.key] = True 

        # detecter si la touche espace est enclenchée pour lancer notre projectile 
            if event.key == pygame.K_SPACE : 
                game.player.launch_projectile()
        elif event.type == pygame.KEYUP :
            game.pressed[event.key] = False 

        elif event.type == pygame.MOUSEBUTTONDOWN :
            if play_button_rect.collidepoint(event.pos) :
                #mettre le jeu en mode "lancé"
                game.start()
    # fixer le nombre de FPS sur ma clock
    clock.tick(FPS)