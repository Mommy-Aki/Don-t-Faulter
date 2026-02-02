import pygame
from pathlib import Path

class Movement:
    ScreenOffset = 0
    
class Scene:
    #BackgroundImage = pygame.image.load("")

    class Objects:
        class Flower:
            Spritesheet = pygame.image.load(Path("./Assets/Monsters/BudgetFlowey.png").absolute())
            
if __name__ == "__main__":
    New = Scene.Objects.Flower.Spritesheet
    
    print(New)