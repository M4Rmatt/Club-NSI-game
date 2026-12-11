import pygame 
import random 
import animation 
# créer une classe qui va gérer la notion de monstre sur notre jeu
class Monster(animation.AnimationSprite) :
    
    def __init__(self, game, name, size, offset = 0) :
        super().__init__(name, size)  
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 0.3
        self.rect = self.image.get_rect()
        self.rect.x = 900 + random.randint(0, 300)
        self.rect.y = 540 - offset
        self.start_animation()

    def set_speed(self, speed) :
        self.default_speed = speed
        self.velocity = random.randint(1, speed)
    def damage(self, amount) :
        #Infliger les degats
        self.health -= amount

        if self.health <= 0 :
            self.rect.x = 900 + random.randint(0, 300)
            self.velocity = random.randint(1, self.default_speed)
            self.health = self.max_health

    def update_animation(self) :
        self.animate(loop = True)

    def update_health_bar(self, surface) :

        # dessiner notre barre de vie
        pygame.draw.rect(surface, (105, 82, 82), [self.rect.x + 10, self.rect.y - 20, self.max_health, 5])
        pygame.draw.rect(surface, (255, 10, 10), [self.rect.x + 10, self.rect.y - 20, self.health, 5] ) 
        

    def forward(self) :
        # le deplacement ne se fait que si il n'y a point de collision avec un groupe de joueur
        if not self.game.check_collision(self, self.game.all_players) :
            self.rect.x -= self.velocity
        # si le monstre est en collision avec le joueur 
        else :
            # infliger des degats ( au joueur )
            self.game.player.damage(self.attack)

# definir une classe pour la momie 
class Mummy(Monster) :

    def __init__(self, game) :
        super().__init__(game, "mummy", (130, 130))
        self.set_speed(3)

# definir une classe pour le monstre alien
class Alien(Monster) :

    def __init__(self, game) :
        super().__init__(game, "alien", (300, 300), 130)
        self.health = 250
        self.max_health = 250
        self.attack = 0.8
        self.set_speed(1)

