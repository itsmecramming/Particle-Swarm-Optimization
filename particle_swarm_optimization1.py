# Particle Swarm Optimization Example 1: Sphere Function Minimization
# This example finds the global minimum of the Sphere function f(x, y) = x^2 + y^2.
# The global minimum is at (0,0) with f(0,0) = 0.

import random

num_particles = 30
num_iterations = 50
w = 0.5  # Inertia weight
c1 = 1.5 # Cognitive constant
c2 = 1.5 # Social constant

def evaluate(position):
    x, y = position
    return x**2 + y**2

class Particle:
    def __init__(self):
        self.position = [random.uniform(-10, 10), random.uniform(-10, 10)]
        self.velocity = [random.uniform(-1, 1), random.uniform(-1, 1)]
        self.best_position = list(self.position)
        self.best_score = evaluate(self.position)

def pso():
    particles = [Particle() for _ in range(num_particles)]
    global_best_position = list(particles[0].position)
    global_best_score = particles[0].best_score
    
    for iteration in range(num_iterations):
        for particle in particles:
            score = evaluate(particle.position)
            
            # Update personal best
            if score < particle.best_score:
                particle.best_score = score
                particle.best_position = list(particle.position)
                
            # Update global best
            if score < global_best_score:
                global_best_score = score
                global_best_position = list(particle.position)
                
        for particle in particles:
            for i in range(2): # 2 dimensions (x, y)
                r1, r2 = random.random(), random.random()
                
                # Velocity update
                cognitive_velocity = c1 * r1 * (particle.best_position[i] - particle.position[i])
                social_velocity = c2 * r2 * (global_best_position[i] - particle.position[i])
                particle.velocity[i] = w * particle.velocity[i] + cognitive_velocity + social_velocity
                
                # Position update
                particle.position[i] += particle.velocity[i]
                
        print(f"Iteration {iteration+1} | Best Position: ({global_best_position[0]:.4f}, {global_best_position[1]:.4f}) | Best Score: {global_best_score:.6f}")

if __name__ == "__main__":
    pso()
