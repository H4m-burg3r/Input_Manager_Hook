import time
from Fixed_Update import *

last_time = time.time()

fixed_timer = 0
fixed_delta_time = 1/60

running = True

while running:
    delta_time = time.time() - last_time
    last_time = time.time()

    fixed_timer += delta_time

    #Is true every 60 frames
    if fixed_timer >= fixed_delta_time:

        running = FixedUpdate()
        
        fixed_timer -= fixed_delta_time

    