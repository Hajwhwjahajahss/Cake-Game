from pygame import *
from random import randint
from time import time as timer


#background music
mixer.init()
mixer.music.load('cafe.ogg')
mixer.music.play()
cake_sound = mixer.Sound('cake.ogg')
nom_sound = mixer.Sound('nom.ogg')
uhoh_sound = mixer.Sound('loser.ogg')
yay_sound = mixer.Sound('yay.ogg')

#fonts and labels
font.init()
font2 = font.Font(None, 36)
font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))


#image
img_back = "cafe.jpg"
img_player = "bartender.png"
img_cos = "costumer.png"
img_cake = "cake.png"
img_btn = 'button.png'

score = 0
lost = 0
max_lost = 5
goal = 20 # how many ships need to be hit to win
life = 5 #Life Point


class GameSprite(sprite.Sprite):
   def __init__  (self, player_image, player_x, player_y, size_x, size_y, player_speed):
       sprite.Sprite.__init__(self)


       self.image = transform.scale(image.load(player_image), (size_x, size_y))
       self.speed = player_speed


       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y


   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
   #method to control the sprite with arrow keys
   def update(self):
       keys = key.get_pressed()
       if keys[K_LEFT] and self.rect.x > 5:
           self.rect.x -= self.speed
       if keys[K_RIGHT] and self.rect.x < win_width - 80:
           self.rect.x += self.speed


   def cake(self):
       cake = Cake(img_cake, self.rect.centerx, self.rect.top, 60, 70, -50)
       cakes.add(cake)


class Costumer(GameSprite):
   def update(self):
       self.rect.y += self.speed
       global lost


       if self.rect.y > win_height:
           self.rect.x = randint(80, win_width - 80)
           self.rect.y = 0
           lost = lost + 1


class Cake(GameSprite):
   def update(self):
       self.rect.y += self.speed


       if self.rect.y < 0:
           self.kill()

class Button(sprite.Sprite):
    def __init__(self, image_name, x, y, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(image_name), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
  

#create a window
win_width = 700
win_height = 500
display.set_caption("Cake  Game")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))


ship = Player(img_player, 5, win_height - 200, 180, 200, 100)
btn_shoot = Button(img_btn, win_width - 120, win_height - 100, 80, 80)


costumers = sprite.Group()
for i in range(1, 6):
   print('costumer ke ', i, 'kecepatan = ', randint(1, 7))
   costumer = Costumer(img_cos, randint(150, win_width - 150), -150, 150, 150, randint(1, 5))
   costumers.add(costumer)

cakes = sprite.Group()
finish = False


#Main loop
run = True
rel_time = False #flag in charge of reload
num_cake = 0 #variable to count shots




while run:
   for e in event.get():
       if e.type == QUIT:
           run = False


       elif e.type == MOUSEBUTTONDOWN:
           if e.button == 1:
               if btn_shoot.rect.collidepoint(e.pos):
                 cake_sound.play()
                 ship.cake()

           #check how many shots have been fired and whether reload is in progress
           if num_cake < 5 and rel_time == False:
               num_cake = num_cake + 1
               cake_sound.play()
               ship.cake()


           if num_cake >= 5 and rel_time == False : #if the player fired 5 shots
               last_time = timer() #record time when this happened
               rel_time = True #set the reload flag


   if not finish:
       window.blit(background, (0,0))


       text = font2.render("Score: " + str(score), 2, (255, 255, 255))
       window.blit(text, (10, 20))


       text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
       window.blit(text_lose, (10, 50))


       ship.update()
       costumers.update()
       cakes.update()


       ship.reset()
       costumers.draw(window)
       cakes.draw(window)
       btn_shoot.draw()


       if rel_time == True:
           now_time = timer() #read time


           if now_time - last_time < 2: #before 3 seconds are over, display reload message
               reload = font2.render('Wait...', 1, (150, 0, 0))
               window.blit(reload, (260, 460))
           else:
               num_cake = 0 #set the bullets counter to zero
               rel_time = False #reset the reload flag




       # bullet-monster collision check (both monster and bullet disappear upon touching)
       collides = sprite.groupcollide(costumers, cakes, True, True)
       for c in collides:
           # this loop will be repeated as many times as monsters are killed
           score = score + 2
           nom_sound.play()
           costumer = Costumer(img_cos, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
           costumers.add(costumer)

       if lost >= max_lost:
           finish = True
           uhoh_sound.play()
           window.blit(lose, (200, 200))

       # win check: how many points did you score?
       if score >= goal:
           finish = True
           yay_sound.play()
           window.blit(win, (200, 200))




       display.update()
   time.delay(50)


