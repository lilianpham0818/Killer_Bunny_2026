import pygame
from pathlib import Path
from random import randint
from math import atan2,sin,cos

class Level():
    def __init__(self):
        self.level_num = 1 #start at first level
        self.score = 0
        self.bad_group = pygame.sprite.Group()
        
        #to make enemies in current level
        self.start_level()

    def start_level(self):   
        #add bad to next level
        for b in range(10): #hard code 10 cuz thats how many bad guys I want
            self.bad_group.add(Bad(level=self.level_num)) #use add  cuz its a sprite... :(

    def next_level(self):
        #increase the level
        self.level_num += 1
        self.start_level()
        
#     def score_tracter(self):
    
#     def high_score(self):
        
        
class Bad(pygame.sprite.Sprite):
    def __init__(self,level=1):
        pygame.sprite.Sprite.__init__(self)
        self.ASSETS = Path(r"images")
        
        self.image=pygame.image.load(self.ASSETS / 'bad.png').convert_alpha()
        self.level = level
        self.x=randint(32,448) #hard code where they can go (this is the bounds of the bunny)
        self.y=randint(32, 208)
        self.rect=self.image.get_rect(center=(self.x,self.y))
        
        self.speed = 0.001 #as the level goes up, the speed of the bad is faster
        self.dead = False
    
    def hit(self):
        self.dead = True

    def update(self,b_x,b_y):
        self.speed = 0.001 * self.level
        if self.dead:
            self.kill()
            return
        
        #make the positon where the bunny is
        x = b_x
        y = b_y
          
        #find the angle to the bunny with position
        dx = x - self.x
        dy = y - self.y
        angle = atan2(dy,dx)
        
        #make this the new path
        self.x += cos(angle) * self.speed
        self.y += sin(angle) * self.speed

        #rect position
        self.rect.center = (self.x, self.y)     
        
class Laser:
    def __init__(self,x,y,speed=0.5):
        self.ASSETS = Path(r"images")
        
        #vars
        self.x = x
        self.y = y
        self.speed = speed
        
        #make laser
        raw_image = pygame.image.load(self.ASSETS / 'laser.png').convert_alpha()
        self.image = pygame.transform.rotozoom(raw_image,0, 0.8)
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))
        
    def update(self,bunny_turned):
        self.turned = bunny_turned
        
        #only moving in x (how to change to shooting both ways)
        if self.turned:
            self.x -= self.speed
        else:
            self.x += self.speed
        
        self.rect.center = (int(self.x), int(self.y))
    
    def draw(self, screen):
        screen.blit(self.image,self.rect)
        
        
class Bunny(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        
        self.ASSETS = Path(r"images")
        #make the surface (hard code SIZE)
        self.image = pygame.Surface((16,16),pygame.SRCALPHA)
        
        self.st_b = pygame.image.load(self.ASSETS / 'st_b.png')
        self.r_b = pygame.image.load(self.ASSETS / 'r_b.png')
        #pygame.transform.flip(,True, False) make and update image
        self.image.blit(self.st_b,(0,0))
        self.x = x
        self.y = y
        self.turned = False
        
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.speed = 16 #hard code tiles size
        
    def draw(self,screen):
        #self.rect.center = (self.x,self.y)
        screen.blit(self.image,(self.x,self.y))
        
    def check_keys(self,w,h):
        key = pygame.key.get_pressed()
        
        if key[pygame.K_UP]:
            self.y -=0.01
            self.image.blit(self.r_b,(0,0))
            
        if key[pygame.K_DOWN]:
            self.y +=0.01
            self.image.blit(self.r_b,(0,0))
            
        if key[pygame.K_LEFT]:
            self.x -= 0.01
            self.image = pygame.transform.flip(self.r_b, True, False)
            self.turned = True

        if key[pygame.K_RIGHT]:
            self.x += 0.01
            self.image = self.r_b
            self.turned = False
            
        
        #make a smaller square from 32 in from outside edges 
        bound = 32
        half_w = self.rect.w // 2
        half_h = self.rect.h // 2

        # Stops the character 32 pixels away from every screen edge
        self.x = max(half_w + bound, min(w - half_w - bound, self.x))
        self.y = max(half_h + bound, min(h - half_h - bound, self.y))
        self.rect.center = (int(self.x),int(self.y))
    
        
class Background:
    def __init__(self,TS):
        self.ASSETS = Path(r"images")
        self.TS = TS
    
    def home_bg(self,SIZE):
        self.h_bg = pygame.Surface(SIZE)
        
        #sky
        sky = pygame.image.load(self.ASSETS / "sky.png")
        for x in range(0, 15*self.TS, self.TS):#you hard coded the size lol 
            for y in range(0, 15*self.TS, self.TS):
                self.h_bg.blit(sky,(x,y))
        
        #grass
        g_fp = self.ASSETS / "grass.png"
        g = pygame.image.load(g_fp)
        for x in range(0, 15*self.TS, self.TS):#you hard coded the size lol 
            for y in range(11*self.TS, 15*self.TS, self.TS):
                self.h_bg.blit(g,(x,y))
                
        #bunny
        b_fp = self.ASSETS / "bunny.png"
        b = pygame.image.load(b_fp)
        
        image = pygame.transform.rotozoom(b,0,2.5)
        self.h_bg.blit(image,(2*self.TS,9*self.TS)) #hard coded postion cuz i wanted it there lol
                
    def make_bg(self,SIZE,W,H):
        self.bg = pygame.Surface(SIZE)
    
        #grass
        g_fp = self.ASSETS / "grass.png"
        g = pygame.image.load(g_fp)
        
        #normal grass
        for x in range(0,(30*self.TS)): #you hard coded the size lol 
            for y in range(0,(15*self.TS)):
                self.bg.blit(g,(x,y))
                
        #trees
        BL_fp = self.ASSETS / "BL-tree.png"
        BR_fp = self.ASSETS / "BR-tree.png"
        L_fp = self.ASSETS / "L-tree.png"
        R_fp = self.ASSETS / "R-tree.png"
        BL = pygame.image.load(BL_fp)
        BR = pygame.image.load(BR_fp)
        L = pygame.image.load(L_fp)
        R = pygame.image.load(R_fp)
        
        H_trees = H//self.TS
        W_trees = W//self.TS
        
        #add trees
        for w in range(0, W_trees, 2): # 2 steps by 2 steps cuz trees are 4 boxes
            for h in range(0, H_trees, 2):
                edge = (w == 0 or w >= W_trees - 2 or h == 0 or h >= H_trees - 2)
                #is x and y at the start at the edge or 2 TS before the end edge
                if edge:  #if it is then the statement is true
                    x = w * self.TS
                    y = h * self.TS
                    
                    # blit the trees in the right positions
                    self.bg.blit(L, (x, y))
                    self.bg.blit(R, (x + self.TS, y))
                    self.bg.blit(BL, (x, y + self.TS))
                    self.bg.blit(BR, (x + self.TS, y + self.TS))

                    
        self.rect = self.bg.get_rect()
        
    def draw_home(self,screen):
        screen.blit(self.h_bg,(0,0))
    
    def draw(self,screen):
        screen.blit(self.bg,(0,0))

class Font:
    def __init__(self,W,H,words,size):
        #make words with font
        self.font = 'PixelifySans-Regular.ttf'
        self.title_font = pygame.font.Font(self.font,size)
        self.title_surface = self.title_font.render(words,1,(255,255,255))
        self.title_rect = self.title_surface.get_rect()
        self.title_rect.center = (W,H)
        
    def draw(self,screen): #screen is what you want to blit it to
        screen.blit(self.title_surface, self.title_rect)
        #make it exactly like the ship and island
        
 