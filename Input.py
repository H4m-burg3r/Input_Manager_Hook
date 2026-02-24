import ctypes
from ctypes import wintypes
#Windows VK Codes for Mousebuttons
#----------------
MOUSE_KEY_CODE_LEFT = 0x01
MOUSE_KEY_CODE_RIGHT = 0x02
MOUSE_KEY_CODE_MIDDLE = 0x04
MOUSE_KEY_CODE_SIDE_1 = 0x05
MOUSE_KEY_CODE_SIDE_1 = 0x06
#----------------
#Windows VK Codes for General keys
#----------------
KEY_CODE_ESCAPE = 0x1B
#----------------
#Windows VK Codes for 0-9
#----------------
KEY_CODE_0 = 0x30
KEY_CODE_1 = 0x31
KEY_CODE_2 = 0x32
KEY_CODE_3 = 0x33
KEY_CODE_4 = 0x34
KEY_CODE_5 = 0x35
KEY_CODE_6 = 0x36
KEY_CODE_7 = 0x37
KEY_CODE_8 = 0x38
KEY_CODE_9 = 0x39
#----------------
#Windows VK Codes for A-Z
#----------------
KEY_CODE_A = 0x41
KEY_CODE_B = 0x42
KEY_CODE_C = 0x43
KEY_CODE_D = 0x44
KEY_CODE_E = 0x45
KEY_CODE_F = 0x46
KEY_CODE_G = 0x47
KEY_CODE_H = 0x48
KEY_CODE_I = 0x49
KEY_CODE_J = 0x4A
KEY_CODE_K = 0x4B
KEY_CODE_L = 0x4C
KEY_CODE_M = 0x4D
KEY_CODE_N = 0x4E
KEY_CODE_O = 0x4F
KEY_CODE_P = 0x50
KEY_CODE_Q = 0x51
KEY_CODE_R = 0x52
KEY_CODE_S = 0x53
KEY_CODE_T = 0x54
KEY_CODE_U = 0x55
KEY_CODE_V = 0x56
KEY_CODE_W = 0x57
KEY_CODE_X = 0x58
KEY_CODE_Y = 0x59
KEY_CODE_Z = 0x5A
#----------------
#Windows VK Codes for Numpad 0-9
#----------------
KEY_CODE_NUMPAD_0 = 0x60
KEY_CODE_NUMPAD_1 = 0x61
KEY_CODE_NUMPAD_2 = 0x62
KEY_CODE_NUMPAD_3 = 0x63
KEY_CODE_NUMPAD_4 = 0x64
KEY_CODE_NUMPAD_5 = 0x65
KEY_CODE_NUMPAD_6 = 0x66
KEY_CODE_NUMPAD_7 = 0x67
KEY_CODE_NUMPAD_8 = 0x68
KEY_CODE_NUMPAD_9 = 0x69

user32 = ctypes.windll.user32

def Is_Key_Down(_vk_code_):
    return user32.GetAsyncKeyState(_vk_code_) & 0x8000 != False