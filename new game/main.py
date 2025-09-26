from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app=Ursina()

#Make the platform
base = Entity(model=Grid(20,20), scale=50, color=color.white, rotation_x=90, y=-1, collider="box")
water = Entity(model=Plane(subdivisions=(2,8)), scale=50, texture="water.jpg", rotation_x=0, y=-0.5)

#walls


#Start/finish point
start = Entity(model="cube", scale=(2, 1, 2), color=color.green, texture="wood.jpg", collider="box", x=0, z=0)
finish = Entity(model="cube", scale=(2, 1, 2), color=color.green, texture="wood.jpg", collider="box", x=0, z=20)

#Grid to track Block positions
grid = []

for _ in range(20):
    for _ in range(20):
        grid.append(0)

# List Comprehension
grid = [[0 for _ in range(20)] for _ in range(20)]
blocks = []

def generate_blocks():
    global blocks, grid
    for block in blocks:
        destroy(block)
    
    blocks = []

    #Make a clear path from start to finish
    for z in range(1, 20):
        grid[z][10] = 1
    
    def is_valid_pos(x,z):
        return 0 <= x < 20 and grid[z][x] == 0

    for z in range(1, 19, 3):
        for _ in range(3):
            while True:
                x = random.choice(range(1, 20, 3))
                if is_valid_pos(x, z):
                    grid[z][x] = 1
                    break
            block = Entity(model="cube", scale=(2,1,2), texture="wood.jpg", collider="box", x=x-10, z=z)
            blocks.append(block)

generate_blocks()

#Player
player = FirstPersonController()

#update
def update():
    if held_keys["escape"]:
        application.quit()


if __name__ == "__main__":
    app.run()