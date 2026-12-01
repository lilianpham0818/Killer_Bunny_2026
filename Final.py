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
clock=pygame.time.Clock()

#song playing in the background
song = pygame.mixer.Sound('Jealous.mp3')

#backgorunds
h_bg = Background(TS)
h_bg.home_bg(HE_SIZE)
#home screen
main_title = Font(H/2,H/2-50,'KILLER BUNNY',30)
sub1_title = Font(H/2,H/2,'press ENTER to start',10)
sub2_title = Font(H/2,H/2+10,'press SPACE to leave',10)

#main game
bg = Background(TS)
bg.make_bg(SIZE,W,H)

#end screen
black = (0,0,0)
bg_end = pygame.Surface(HE_SIZE)
bg_end.fill(black)
end_title = Font(H/2,H/2-50,'GAME OVER...',30)
leave_title = Font(H/2,H/2+10,'press SPACE to leave',10)
retry_title = Font(H/2,H/2,'press ENTER to go back to the home screen',10)

#level
score = 0
level = Level(score) #makes number of bad guys based on the level

#bunny
bunny = Bunny(W/2,H/2)
#bad
bad_group = pygame.sprite.Group()
    
#laser
lasers = [] #keeping track of how many laser we have

#loop
running = True  
while running:
    song.play() #add the background song
    home = True
    main = False
    end = False
 
    #home screen
    while home:
        h_bg.draw_home(screen)
        main_title.draw(screen)
        sub1_title.draw(screen)
        sub2_title.draw(screen)
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            if e.type == pygame.QUIT:
                running = False
                home = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN: #start the game
                    home = False
                    main = True
                    screen = pygame.display.set_mode(SIZE)
                    
                if e.key == pygame.K_SPACE: #leave
                    home = False
                    running = False
    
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
                    zap.play() #every time you shoot it plays
                    lasers.append(Laser(bunny.x,bunny.y))
                
            if hit_bunny: #you need to add a health bar
                main = False
                end = True
                screen = pygame.display.set_mode(HE_SIZE)
        #laser
        for l in lasers[:]: #this makes sure that the laser is come from the bunny
            l.update((bunny.turned)) #and going the right way
            if l.x < 0 or l.x > W or l.y < 0 or l.y> H: #gets rid of laser using the bounds
                lasers.remove(l)
        
        for l in lasers[:]: #now if the laser hits the bad...
            for bad in level.bad_group:
                if l.rect.colliderect(bad.rect):
                    if not bad.dead: #then it kills the bad 
                        bad.hit()
                        score += 200 #adding to the score
            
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
        
        #show score
        show_score = Font(65,40,f'SCORE:{score}',20)
        show_score.draw(screen)

        #flip
        pygame.display.flip()
        clock.tick(60)
        
            
    #end
    while end:
        final_score = Font(H/2,H/2-20,f'SCORE: {score}',30)
        screen.blit(bg_end,(0,0))
        
        final_score.draw(screen)
        end_title.draw(screen)
        leave_title.draw(screen)
        retry_title.draw(screen)
        
        pygame.display.flip()
        events = pygame.event.get()
        for e in events:
            if e.type == pygame.QUIT:
                running = False
                end = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE: #leave the game
                    end = False
                    running = False
                    
                if e.key == pygame.K_RETURN: #go back to the home screen
                    end = False
                    home = True
                    song.stop()
                    score = 0
                    level.bad_group.empty() #sprite.Group.empty()
                    level.next_level()
            

pygame.quit()   
    