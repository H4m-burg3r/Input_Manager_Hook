import ctypes
from ctypes import wintypes
#Windows key Codes for Mousebuttons
#----------------
MOUSE_KEY_CODE_LEFT     = 0x01
MOUSE_KEY_CODE_RIGHT    = 0x02
MOUSE_KEY_CODE_MIDDLE   = 0x04
MOUSE_KEY_CODE_SIDE_1   = 0x05
MOUSE_KEY_CODE_SIDE_1   = 0x06
#----------------
#Windows key Codes for General keys
#----------------
KEY_CODE_BACK           = 0x08
KEY_CODE_TAB            = 0x09
KEY_CODE_ENTER          = 0x0D
KEY_CODE_ESCAPE         = 0x1B
KEY_CODE_SHIFT_LEFT     = 0xA0
KEY_CODE_SHIFT_RIGHT    = 0xA1
#----------------
#Windows key Codes for 0-9
#----------------
KEY_CODE_0              = 0x30
KEY_CODE_1              = 0x31
KEY_CODE_2              = 0x32
KEY_CODE_3              = 0x33
KEY_CODE_4              = 0x34
KEY_CODE_5              = 0x35
KEY_CODE_6              = 0x36
KEY_CODE_7              = 0x37
KEY_CODE_8              = 0x38
KEY_CODE_9              = 0x39
#----------------
#Windows key Codes for A-Z
#----------------
KEY_CODE_A              = 0x41
KEY_CODE_B              = 0x42
KEY_CODE_C              = 0x43
KEY_CODE_D              = 0x44
KEY_CODE_E              = 0x45
KEY_CODE_F              = 0x46
KEY_CODE_G              = 0x47
KEY_CODE_H              = 0x48
KEY_CODE_I              = 0x49
KEY_CODE_J              = 0x4A
KEY_CODE_K              = 0x4B
KEY_CODE_L              = 0x4C
KEY_CODE_M              = 0x4D
KEY_CODE_N              = 0x4E
KEY_CODE_O              = 0x4F
KEY_CODE_P              = 0x50
KEY_CODE_Q              = 0x51
KEY_CODE_R              = 0x52
KEY_CODE_S              = 0x53
KEY_CODE_T              = 0x54
KEY_CODE_U              = 0x55
KEY_CODE_V              = 0x56
KEY_CODE_W              = 0x57
KEY_CODE_X              = 0x58
KEY_CODE_Y              = 0x59
KEY_CODE_Z              = 0x5A
#----------------
#Windows key Codes for Numpad 0-9
#----------------
KEY_CODE_NUMPAD_0       = 0x60
KEY_CODE_NUMPAD_1       = 0x61
KEY_CODE_NUMPAD_2       = 0x62
KEY_CODE_NUMPAD_3       = 0x63
KEY_CODE_NUMPAD_4       = 0x64
KEY_CODE_NUMPAD_5       = 0x65
KEY_CODE_NUMPAD_6       = 0x66
KEY_CODE_NUMPAD_7       = 0x67
KEY_CODE_NUMPAD_8       = 0x68
KEY_CODE_NUMPAD_9       = 0x69
#----------------
#WinAPI Setup
#----------------
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

WH_KEYBOARD_LL = 13

WM_KEY_DOWN = 0x0100
WM_KEY_UP = 0x0101
WM_SYS_KEY_DOWN = 0x0104
WM_SYS_KEY_UP = 0x0105
#-------------
#Structure definition WinAPI
#-------------
LRESULT = ctypes.c_long

Pressed_Keys = set()
Last_Frame_Keys = set()

class Keyboard_DLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("keyCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

Low_Level_Keyboard_Proc = ctypes.WINFUNCTYPE(
        LRESULT,
        wintypes.WPARAM,
        wintypes.LPARAM,
        ctypes.POINTER(Keyboard_DLLHOOKSTRUCT)
    )

#-------------
# Functions for use
#-------------
@Low_Level_Keyboard_Proc
def Hook_Proc(_nCode_, _wParam_, _lParam_):
    #Check for key pushes
    if _nCode_ == 0:
        keyboard = _lParam_.contents
        key = keyboard.keyCode

        #Key Down
        if _wParam_ in (WM_KEY_DOWN, WM_SYS_KEY_DOWN):
            Pressed_Keys.add(key)
        #Key Up
        elif _wParam_ in (WM_KEY_UP, WM_SYS_KEY_UP):
            Pressed_Keys.discard(key)

        # End message loop
        if key == KEY_CODE_ESCAPE and _wParam_ in (WM_KEY_DOWN, WM_SYS_KEY_DOWN):
            user32.PostQuitMessage(0)
    
    return user32.CallNextHookEx(None, _nCode_, _wParam_, _lParam_)

def Init_Hook():
    hook = user32.SetWindowsHookExW(
        WH_KEYBOARD_LL,
        Hook_Proc,
        None,
        0
    )

    if not hook:
        raise ctypes.WinError()
    
    return hook

#Original Name: "Pump_Message_Loop"
def Capture_Start_Frame():
    msg = wintypes.MSG()
    PM_REMOVE = 0x0001

    while user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, PM_REMOVE):
        user32.TranslateMessage(ctypes.byref(msg))
        user32.DispatchMessageW(ctypes.byref(msg))

def Capture_End_Frame():
    global Last_Frame_Keys
    Last_Frame_Keys = Pressed_Keys.copy()

    
def End_Loop(_hook_):
    user32.UnhookWindowsHookEx(_hook_)
    print("Hook deleted. Programm closed")

#-------------
#Check for Keys as functions
#-------------
def Is_Key_Pressed(_key_code_: int) -> bool:
    return _key_code_ in Pressed_Keys

def Is_Key_Down(_key_code_ : int) -> bool:
    return _key_code_ in Pressed_Keys and _key_code_ not in Last_Frame_Keys

