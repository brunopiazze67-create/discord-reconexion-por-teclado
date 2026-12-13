
import time
import keyboard
import pyautogui
import pygetwindow as gw

channel_position = None

def save_channel():
    global channel_position
    channel_position = pyautogui.position()
    print(f"Canal guardado: {channel_position}")

def reconnect():
    if channel_position is None:
        print("Primero registra el canal con F6")
        return

    windows = gw.getWindowsWithTitle("Discord")

    if not windows:
        print("Discord no está abierto")
        return

    discord = windows[0]

    if discord.isMinimized:
        discord.restore()

    discord.activate()
    time.sleep(0.7)

    pyautogui.click(
        channel_position.x,
        channel_position.y
    )

    print("Intento de reconexión realizado")

keyboard.add_hotkey("F6", save_channel)
keyboard.add_hotkey("F8", reconnect)

print("Discord Reconnect Assistant iniciado")
print("F6 = Guardar canal")
print("F8 = Reconectar")
print("F9 = Salir")

keyboard.wait("F9")
