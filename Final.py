import pygame
from helper import Background,Bunny,Laser,Bad,Font,Level
#varibles
TS = 16
W =30*TS
H = 15*TS
HE_SIZE = (H,H)
SIZE = (W,H)

pygame.init()

#screen
#he_screen = pygame.display.set_mode(HE_SIZE)
screen = pygame.display.set_mode(HE_SIZE)

#sound for laser
pygame.mixer.init()
zap = pygame.mixer.Sound('Laser blast sound.mp3')

#song playing in the background
song = pygame.mixer.Sound('stupid song.mp3')
#backgorunds
h_bg = Background(TS)
h_bg.home_bg(HE_SIZE)
main_title = Font(H/2,H/2-50,'KILLER BUNNY',30)
sub_title = Font(H/2,H/2+10,'press spacebar to start',10)

bg = Background(TS)
bg.make_bg(SIZE,W,H)

black = (0,0,0)
bg_end = pygame.Surface(HE_SIZE)
bg_end.fill(black)
end_title = Font(H/2,H/2-50,'GAME OVER...',30)
leave_title = Font(H/2,H/2+10,'press spacebar to leave',10)

#level
level = Level() #makes number of bad guys based on the level

#bunny
bunny = Bunny(W/2,H/2)
#bad
bad_group = pygame.sprite.Group()
    
#laser
lasers = [] #keeping track of how many laser we have

#loop
running = True  
while running:
    song.play()
    home = True
    main = False
    end = False
 
    #home screen
    while home:
        
        h_bg.draw_home(screen)
        main_title.draw(screen)
        sub_title.draw(screen)
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            if e.type == pygame.QUIT:
                running = False
                home = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    home = False
                    main = True
                    screen = pygame.display.set_mode(SIZE)
    
    #main game
    ##becasue you changed the bad to now be made base on the level.. you have to have level.bad_grou  p
    while main:
        #add the bg
        bg.draw(screen)
        bunny.draw(screen)
        level.bad_group.draw(screen) #level.bad_group has all the enemies in it 
        level.bad_group.update(bunny.x,bunny.y)
        hit_bunny =  pygame.sprite.spritecollideany(bunny, level.bad_group) 
        
        #events
        events = pygame.event.get()
        for e in events:
            #leaving game
            if e.type == pygame.QUIT:
                running = False
                main = False

            #laser shooting
            elif e.type==pygame.MOUSEBUTTONDOWN: #change to space bar???
                if e.button==True:
                    zap.play()
                    lasers.append(Laser(bunny.x,bunny.y))
                
            if hit_bunny: #you need to add a health bar
                main = False
                end = True
                screen = pygame.display.set_mode(HE_SIZE)
        #laser
        for l in lasers[:]:
            l.update((bunny.turned))
            if l.x < 0 or l.x > W or l.y < 0 or l.y> H:
                lasers.remove(l)
        
        for l in lasers[:]:
            for bad in level.bad_group:
                if l.rect.colliderect(bad.rect):
                    if not bad.dead:
                        bad.hit()
                        level.score += 200 #adding to the score
            
                    lasers.remove(l)
                    break
        
        #check to see if there is no more bad before starting the new level
        if len(level.bad_group) == 0:
            level.next_level()
                
        #draw/check 
        bunny.check_keys(W,H)
        bunny.update()
        #bunny.update_image()
        
        bunny.draw(screen)
        for l in lasers:
            l.draw(screen)
        
        #flip
        pygame.display.flip()
            
    #end
    while end:
        screen.blit(bg_end,(0,0))
        end_title.draw(screen)
        leave_title.draw(screen)
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            if e.type == pygame.QUIT:
                running = False
                end = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    end = False
                    running = False 
            

pygame.quit()   
    