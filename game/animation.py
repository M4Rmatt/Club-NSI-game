import pygame 

# définir la classe qui va s'occuper des animations de notre jeu
class AnimationSprite(pygame.sprite.Sprite) :

    # définir les choses à faire à la création de l'entité
    def __init__(self, sprite_name, size = (200, 200)) :
        super().__init__()
        self.size = size 
        self.image = pygame.image.load(f"/home/aubrac/Bureau/CLUB NSI/PygameAssets-main/{sprite_name}/{sprite_name}1.png")
        self.image = pygame.transform.scale(self.image, size)
        self.current_image = 0 # commencer l'animation à l'image 0
        self.images = animation_images.get(sprite_name) # récupérer les images de ce sprite
        self.animation = False 

    # définir une méthode pour démarrer l'animation de notre sprite
    def start_animation(self) :
        self.animation = True

    # définir une méthode pour animer le sprite
    def animate(self, loop = False) : 
        # vérifier si l'animation est active
        if self.animation : 
            # passer à l'image suivante
            self.current_image += 1
            # vérifier si on a atteint la fin de l'animation
            if self.current_image >= len(self.images) :
                self.current_image = 0 
                # vérifier si l'animation n'est pas en mode boucle
                if loop == False :
                    # désactivation de l'animation
                    self.animation = False
            # mettre à jour l'image de notre sprite
            self.image = self.images[int(self.current_image)]
            self.image = pygame.transform.scale(self.image, self.size)

    # définir une fonction pour charger les images de notre sprite
    def load_animation_images(sprite_name) :
        # charger les 24 images de ce sprite dans le dossier correspondant
        images = []
        # récupérer le chemin du dossier de ce sprite
        path = f"/home/aubrac/Bureau/CLUB NSI/PygameAssets-main/{sprite_name}/{sprite_name}"
        # boucler sur chaque image de ce dossier pour les charger
        for num in range(1, 25) :
            image_path = path + str(num) + '.png'
            images.append(pygame.image.load(image_path))
        # renvoyer la liste d'images
        return images

# définir un dictionnaire qui va contenir les images de chaque sprite
animation_images = {
    "mummy" : AnimationSprite.load_animation_images("mummy"),
    'player' : AnimationSprite.load_animation_images("player"),
    "alien" : AnimationSprite.load_animation_images("alien")
}
