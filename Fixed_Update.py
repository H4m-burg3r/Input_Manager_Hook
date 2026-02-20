import User_Input
import Input

user_Input = User_Input.User_Input()

def FixedUpdate():
    user_Input.Input()
    print("x:", user_Input.x, "|| y:", user_Input.y)

    if Input.Is_Key_Down(Input.KEY_CODE_ESCAPE) == True:
        return False
    return True