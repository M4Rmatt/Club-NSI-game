import pygame
from player import Player
from monster import Monster, Mummy, Alien

class Game : 
    def __init__(self) :
        self.is_playing = False
          # générer notre joueur
        self.all_players = pygame.sprite.Group()
        self.player = Player(self)
        self.all_players.add(self.player)
        self.all_monsters = pygame.sprite.Group()
        self.score = 0
        self.pressed = {}

    def start(self) :
        self.is_playing = True
        self.spawn_monster(Mummy)
        self.spawn_monster(Mummy)
        self.spawn_monster(Alien)

    def game_over(self) :
        # remettre le jeu a neuf, supprimer les monstres, remettre la barre de vie du joueur a 100
        self.all_monsters = pygame.sprite.Group()
        self.player.health = self.player.max_health
        self.score = 0
        self.is_playing = False
       
    def update(self, screen) :

        # afficher le score 
        font = pygame.font.Font("monospace", 16)
        score_text = font.render(f"Score : {self.score}", 1, (0, 0, 0))
        screen.blit(score_text, (20, 20))   

        #appliquer l'image du joueur
        screen.blit(self.player.image, self.player.rect)

        self.player.update_health_bar(screen)

        self.player.update_animation()

            #recuperer les projectiles du joueur 
        for projectile in self.player.all_projectile :
            projectile.move()
        
            # recuperer les monstres de notre jeu
        for monster in self.all_monsters :
            monster.forward()
            monster.update_health_bar(screen)
            monster.update_animation()
        
            # appliquer l'ensemble des images de mon groupe de projectiles 
        self.player.all_projectile.draw(screen) 
        
            # appliquer l'ensemble des monstres 
        
        self.all_monsters.draw(screen)
        
            #vérifier si le joueur souhaite aller a gauche ou a droite 
        
        if self.pressed.get(pygame.K_RIGHT) and self.player.rect.x + self.player.rect.width < screen.get_width() :
            self.player.move_right()
        elif self.pressed.get(pygame.K_LEFT) and self.player.rect.x > -30:
            self.player.move_left()


    def check_collision(self, sprite, group) :
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)

    def spawn_monster(self, monster_class_name) :
        self.all_monsters.add(monster_class_name.__call__(self))