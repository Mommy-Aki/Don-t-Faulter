import pygame
from pathlib import Path



class Static:
    class States:
        On3DS = False # checks if speed should be increased
        Running = True # if game is running
        InGame = False # If In Game
        TimeLimit = 1000 * 60 * 10 # 10 Minutes
        
    class Scenes:
        BackgroundImage = None #pygame.image.load("")
        pass    

    class Objects:
        class Flower:
            Spritesheet = pygame.image.load(Path("./Assets/Monsters/BudgetFlowey.png").absolute()) # spritesheet for flower enemy
    
class CurrentObjects:
    pass
    
    

class Functions:
    def Display():
        Workspace.Screen.Canvas.fill("#AAFFAA")
        pygame.display.flip()
        
    def EventManager():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
        if pygame.key.get_focused():
            Key = pygame.key.get_pressed()
            if Key[pygame] == 1:
                print("baby")
        


class Workspace:
    class Screen:
        Canvas = pygame.display.get_surface()
        ScreenOffset = 0
    

            
if __name__ == "__main__":
    
    
    
    Game = pygame.init()
    pygame.display.set_mode((500,500))
    pygame.display.set_caption("Dienation")
    
    while Static.States.Running:
        
        Functions.Display()