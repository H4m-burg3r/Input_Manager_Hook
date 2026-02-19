import ctypes

VK_W = 0x57
VK_A = 0x41
VK_S = 0x53
VK_D = 0x44
VK_ESC = 0x1B

user32 = ctypes.windll.user32

def Is_Key_Down(_vk_code_):
    return user32.GetAsyncKeyState(_vk_code_) & 0x8000 != 0