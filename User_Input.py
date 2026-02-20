import Input

class User_Input():
    def __init__(self) -> None:
        self.x = 0
        self.y = 0

        self.normalized_x = 0
        self.normalized_y = 0

    def Input(self):
        if Input.Is_Key_Down(Input.KEY_CODE_W) == True:
            self.y = 1
        elif Input.Is_Key_Down(Input.KEY_CODE_S) == True:
            self.y = -1
        else:
            self.y = 0

        if Input.Is_Key_Down(Input.KEY_CODE_D) == True:
            self.x = 1
        elif Input.Is_Key_Down(Input.KEY_CODE_A) == True:
            self.x = -1
        else:
            self.x = 0