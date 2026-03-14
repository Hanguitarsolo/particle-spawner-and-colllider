import pygame
from Particle import Particle
from random import randint
from sys import exit
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, CRIT_RATE, FPS, GRAVITY
def main():
    end_timer_started = False
    end_time = 0
    END_DELAY = 2000  
    pygame.init()
    FONT = pygame.font.SysFont("Arial", 18)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Project-Particle Collider Earclacks Test")
    clock = pygame.time.Clock()
    bg = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    bg.fill((127,127,127))
    
    particles=[]
    n=randint(70,100)
    radius = 24
    while len(particles) < n:
        candidate_pos = (randint(radius + 10, SCREEN_WIDTH - radius - 10), 
                         randint(radius + 10, SCREEN_HEIGHT - radius - 10))
        has_overlap = False
        for p in particles:
            dx = candidate_pos[0] - p.pos[0]
            dy = candidate_pos[1] - p.pos[1]
            distance = (dx*dx + dy*dy)**0.5
            if distance < (radius * 2 + 5):
                has_overlap = True
                break 
        if not has_overlap:
            speed = randint(3,4)
            color = (randint(0, 255), randint(0, 255), randint(0, 255))
            p = Particle(candidate_pos, (1, 1), speed, radius, color)
            # p.name = "Particle " + str(len(particles) + 1)
            particles.append(p)

        
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        screen.blit(bg, (0,0))
        text_surface = FONT.render(f"Particle Collider Simulation | Crit Rate = {CRIT_RATE}", True, (0, 0, 0))
        screen.blit(text_surface, (10, 10))
        # pygame.display.update()
        for particle in particles:
            particle.draw(screen, FONT)
        for particle in particles[:]:
            particle.guidance([0, SCREEN_WIDTH,0, SCREEN_HEIGHT], particles)
        particles = [p for p in particles if not p.dead]
        for particle in particles[:]:
            particle.update_pos([0, SCREEN_WIDTH,0, SCREEN_HEIGHT])
        pygame.display.update()
        clock.tick(FPS)
        if len(particles) == 0:
            if not end_timer_started:
                end_timer_started = True
                end_time = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - end_time >= END_DELAY:
                pygame.quit()
                exit()

        elif len(particles) == 1:
            if not end_timer_started:
                p = particles[0]
                p.speed = 0
                p.vy = 0
                p.frozen = True
                end_timer_started = True
                end_time = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - end_time >= END_DELAY:
                pygame.quit()
                exit()

        else:
            end_timer_started = False


        
if __name__ == "__main__":
    main()