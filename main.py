#-------------
#Import
#-------------
import time
import Input
#-------------
#Delta_Time setup
#-------------
last_time = time.time()

fixed_timer = 0
fixed_delta_time = 1/100
#-------------
#Loop Variables
#-------------
running = True

#-------------
#Input
#-------------
Hook = Input.Init_Hook()
#-------------
#Functions
#-------------
def Fixed_Update() -> bool:
    if Input.Is_Key_Pressed(Input.KEY_CODE_SHIFT_LEFT):
         print("L_SHIFT is pressed")

    if Input.Is_Key_Down(Input.KEY_CODE_SHIFT_RIGHT):
        print("R_SHIFT was pressed")

    if Input.Is_Key_Pressed(Input.KEY_CODE_ESCAPE):
        Input.End_Loop(Hook)
        return False

    return True

while running:
    delta_time = time.time() - last_time
    last_time = time.time()

    fixed_timer += delta_time

    #Is true every (fixed_delta_time / 1) frames
    if fixed_timer >= fixed_delta_time:
        Input.Capture_Start_Frame()

        #Fixed_Update here
        running = Fixed_Update()
        
        Input.Capture_End_Frame()
        fixed_timer -= fixed_delta_time

    time.sleep(0.0001)
