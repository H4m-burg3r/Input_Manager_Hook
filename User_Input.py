import Input
import math

class User_Input():
    def __init__(self) -> None:
        self.x = 0.0
        self.y = 0.0

        self.normalized_x = 0.0
        self.normalized_y = 0.0

    def Input(self):
        if Input.Is_Key_Down(Input.KEY_CODE_W) == True:
            self.y = 1.0
        elif Input.Is_Key_Down(Input.KEY_CODE_S) == True:
            self.y = -1.0
        else:
            self.y = 0.0

        if Input.Is_Key_Down(Input.KEY_CODE_D) == True:
            self.x = 1.0
        elif Input.Is_Key_Down(Input.KEY_CODE_A) == True:
            self.x = -1.0
        else:
            self.x = 0.0

        self.Normalize_Input()

    def Normalize_Input(self):
        magnitude = math.sqrt((self.x * self.x)+(self.y * self.y))

        if magnitude != 0:
            self.normalized_x = self.x / magnitude
                
            self.normalized_y = self.y / magnitude
        else:
            self.normalized_x = 0
            self.normalized_y = 0
            