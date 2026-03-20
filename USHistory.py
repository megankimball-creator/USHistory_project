import pygame

#washington, jeffeson, lincon, rosevelt, wilson

class president:
    def __init__(self):
        #initalize pygame screen and variables
        pygame.init()
        #Find screen width and height 
        self.sizes = pygame.display.get_desktop_sizes()
        self.sw, self.sh = self.sizes[0]

        self.screen = pygame.display.set_mode((self.sw, self.sh-60))
        pygame.display.set_caption('US History Project')
        self.font = pygame.font.SysFont('arial', 25)
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt=0

        #call main 
        self.main()

    def main(self): 
        #create running loop
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            #self.dt = self.clock.tick(60)

        pygame.quit()

    def washington(self):
        #the battle of yorktown
        pass

president()