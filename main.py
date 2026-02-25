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
    global current
    global max_

    if Input.Is_Key_Down(Input.KEY_CODE_SHIFT_LEFT):
        current = Change_State(True, current, max_)
        print(current)

    if Input.Is_Key_Down(Input.KEY_CODE_SHIFT_RIGHT):
        current = Change_State(False, current, max_)
        print(current)

    if Input.Is_Key_Pressed(Input.KEY_CODE_ESCAPE):
        Input.End_Loop(Hook)
        return False

    return True

current = 0
max_ = 4

def Change_State( _increase_ : bool, _current_ : int, _max_ : int):
    if _increase_ == True:
        _current_ += 1
                
    else:            
        _current_ -= 1

    if _current_ == _max_ + 1:
        _current_ = 0
    elif _current_ == -1:
        _current_ =  _max_

    return _current_
    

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
