import pygame 
from projectile import Projectile 
import animation 
class Player(animation.AnimationSprite) :

    def __init__(self, game):
        self.game = game
        super().__init__("player")
        self.health = 100
        self.max_health = 100
        self.attack = 10
        self.velocity = 5
        self.all_projectile = pygame.sprite.Group()
        self.rect = self.image.get_rect()
        self.rect.x = 400
        self.rect.y = 500

    def update_animation(self) :
        self.animate()

    def update_health_bar(self, surface) :
    
            # dessiner notre barre de vie
            pygame.draw.rect(surface, (105, 82, 82), [self.rect.x + 50, self.rect.y + 20, self.max_health, 7])
            pygame.draw.rect(surface, (255, 10, 10), [self.rect.x + 50, self.rect.y + 20, self.health, 7] )

    def damage(self, amount) :
        if self.health - amount > amount :
            self.health -= amount 
        else :
            #si le jouer n'a plus de points de vie 
            self.game.game_over()

    def launch_projectile(self) :
        #creer une nouvelle instance de la classe projectile 
        
        self.all_projectile.add(Projectile(self))
        # demarrer l'animation du lancer de projectile
        self.start_animation()

    def move_right(self) : 
        self.rect.x += self.velocity 
        if not self.game.check_collision(self, self.game.all_monsters) :
            self.rect.x += self.velocity 

    def move_left(self) :
        self.rect.x -= self.velocity
