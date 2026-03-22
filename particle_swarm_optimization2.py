# Particle Swarm Optimization Example 2: 1D Function Optimization
# This example finds the minimum of a simple 1D function f(x) = (x - 3)^2 + 4.
# The minimum occurs at x = 3 with f(3) = 4.

import random

NUM_PARTICLES = 20
NUM_ITERATIONS = 40
INERTIA = 0.7
COGNITIVE = 1.2
SOCIAL = 1.2

def objective_function(x):
    return (x - 3) ** 2 + 4

class Particle:
    def __init__(self):
        self.position = random.uniform(-10, 10)
        self.velocity = random.uniform(-2, 2)
        self.pbest_pos = self.position
        self.pbest_val = objective_function(self.position)

def pso_1d():
    particles = [Particle() for _ in range(NUM_PARTICLES)]
    
    # Initialize global best
    gbest_pos = particles[0].position
    gbest_val = particles[0].pbest_val
    for p in particles:
        if p.pbest_val < gbest_val:
            gbest_val = p.pbest_val
            gbest_pos = p.position

    for t in range(NUM_ITERATIONS):
        for p in particles:
            # Evaluate current position
            current_val = objective_function(p.position)
            
            # Update personal best
            if current_val < p.pbest_val:
                p.pbest_val = current_val
                p.pbest_pos = p.position
                
            # Update global best
            if current_val < gbest_val:
                gbest_val = current_val
                gbest_pos = p.position
                
        for p in particles:
            # Update velocity
            r1 = random.random()
            r2 = random.random()
            cognitive_vel = COGNITIVE * r1 * (p.pbest_pos - p.position)
            social_vel = SOCIAL * r2 * (gbest_pos - p.position)
            p.velocity = INERTIA * p.velocity + cognitive_vel + social_vel
            
            # Update position
            p.position += p.velocity
            
        if t % 5 == 0 or t == NUM_ITERATIONS - 1:
            print(f"Iteration {t}: Global Best Position x = {gbest_pos:.4f}, f(x) = {gbest_val:.4f}")

if __name__ == "__main__":
    pso_1d()
