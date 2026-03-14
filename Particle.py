from functions_geometric import euclidean_distance
import pygame
from constants import PARTICLE_HEALTH, GRAVITY, CRIT_RATE, SCREEN_HEIGHT, SCREEN_WIDTH
from random import randint

class Particle:
    def __init__(self, position, direction, speed, radius, color):
        self.pos = position
        self.dir = direction
        self.speed = speed
        self.radius = radius
        self.color = color
        self.collision_status = False
        self.health = PARTICLE_HEALTH
        # self.name = "Particle"
        self.weight = randint(1, 10)
        self.dead=False
        self.vy = 0.0
        self.bounce = 0.985
        self.frozen = False
    
    def draw(self, screen, font):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)
        hp = max(0, self.health)
        bar_w = 40
        bar_h = 6
        x = self.pos[0] - bar_w // 2
        y = self.pos[1] + self.radius + 5
        pygame.draw.rect(screen, (0,0,0), (x, y, bar_w, bar_h), 1)
        pygame.draw.rect(screen, (0,255,0), (x, y, int(bar_w * hp / PARTICLE_HEALTH), bar_h))

        # text_surf = font.render(self.name, True, (0, 0, 0))
        # text_rect = text_surf.get_rect(center=(self.pos[0], self.pos[1] - self.radius - 8))
        # screen.blit(text_surf, text_rect)
    
    def guidance(self, box, particles):
        self.collision_status = False
        self.boundary_update_dir(box)
        collided = False
        for particle in particles:
            if particle is self:
                continue
            if self.collision_check(particle):
                if not self.collision_status:
                    self.collision_status = True
                    particle.collision_status = True
                    crit = randint(1, 100)
                    if (crit>=CRIT_RATE):
                        self.health -= int(self.weight*particle.speed)*2
                    else:
                        self.health -= int(self.weight*particle.speed)
                    # self.speed *= 0.993
                    self.dir = (self.dir[0], self.dir[1] + GRAVITY)
                    mag = euclidean_distance(self.dir, (0, 0))
                    if mag != 0:
                        self.dir = (self.dir[0]/mag, self.dir[1]/mag)
                    crit = randint(1, 100)
                    if (crit>=CRIT_RATE):
                        particle.health -= int(particle.weight*self.speed)*2
                    else:
                        particle.health -= int(particle.weight*self.speed)
                    # particle.speed *= 0.993
                    particle.dir = (particle.dir[0], particle.dir[1] + GRAVITY)
                    mag = euclidean_distance(particle.dir, (0, 0))
                    if mag != 0:
                        particle.dir = (particle.dir[0]/mag, particle.dir[1]/mag)
                    height_factor = particle.pos[1] / SCREEN_HEIGHT
                    particle.speed += GRAVITY * height_factor

                    if self.health <= 0:
                        self.dead = True
                    if particle.health <= 0:
                        particle.dead = True
                    if self.dead or particle.dead:
                        return

                    self.collision_update_dir(particle)
                  
    
    def boundary_update_dir(self, box):
        if self.pos[0]<=box[0]+self.radius and self.dir[0]<0:
            self.dir = (self.dir[0]*-1, self.dir[1])
        elif self.pos[0]>=box[1]-self.radius and self.dir[0]>0:
            self.dir = (self.dir[0]*-1, self.dir[1])
        if self.pos[1]<=box[2]+self.radius and self.dir[1]<0:
            self.dir = (self.dir[0], self.dir[1]*-1)
        elif self.pos[1]>=box[3]-self.radius and self.dir[1]>0:
            self.dir = (self.dir[0], self.dir[1]*-1)
    
    def collision_update_dir(self, particle):
        x = self.pos[0] - particle.pos[0]
        y = self.pos[1] - particle.pos[1]

        mag = (x*x + y*y) ** 0.5
        if mag == 0:
            return

        self.dir = (x / mag, y / mag)

            
    def collision_check(self, particle):
        if euclidean_distance(particle.pos, self.pos)<=self.radius+particle.radius:
            return True
        else:
            return False
        
    def update_pos(self, box):
        # pos_x=self.pos[0]+self.dir[0]*self.speed
        # pos_y=self.pos[1]+self.dir[1]*self.speed
        # self.pos = (pos_x, pos_y)
        if self.frozen:
            return
        self.vy+=GRAVITY
        posX = self.pos[0] + self.dir[0]*self.speed
        posY = self.pos[1] + self.vy
        floor = box[3]-self.radius
        if posY>=floor:
            posY=floor
            self.vy= -self.vy*self.bounce
            # self.speed*=0.9
        ceiling = box[2]+self.radius
        if posY<=ceiling:
            posY=ceiling
            self.vy *= 0
        left = box[0]+self.radius
        if posX<=left:
            posX=left
            self.dir=(self.dir[0]*-1, self.dir[1])
        right = box[1]-self.radius
        if posX>=right:
            posX=right
            self.dir=(self.dir[0]*-1, self.dir[1])
        self.pos = (int(posX), int(posY))