import asyncio, json, subprocess, socket, platform, webbrowser
import websockets
from pynput.keyboard import Controller, Key

keyboard = Controller()
SYSTEM = platform.system()

MEDIA_KEYS = {
    "playpause": Key.media_play_pause,
    "nexttrack": Key.media_next,
    "prevtrack": Key.media_previous,
    "mute": Key.media_volume_mute,
    "volumeup": Key.media_volume_up,
    "volumedown": Key.media_volume_down,
}
SPECIAL_KEYS = {
    "ctrl": Key.ctrl, "shift": Key.shift, "alt": Key.alt,
    "enter": Key.enter, "space": Key.space, "tab": Key.tab,
    "esc": Key.esc, "f4": Key.f4, "f5": Key.f5,
    "left": Key.left, "right": Key.right, "up": Key.up, "down": Key.down,
}

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()

def execute_action(action_type, value):
    if not value:
        return
    try:
        if action_type == "media":
            k = MEDIA_KEYS.get(value.lower())
            if k:
                keyboard.press(k); keyboard.release(k)
        elif action_type == "hotkey":
            parts = [p.strip().lower() for p in value.split("+")]
            mapped = [SPECIAL_KEYS.get(p, p) for p in parts]
            for k in mapped: keyboard.press(k)
            for k in reversed(mapped): keyboard.release(k)
        elif action_type == "app":
            if value.startswith(("http://", "https://")):
                webbrowser.open(value)
            else:
                if SYSTEM == "Windows":
                    subprocess.Popen(f'start "" "{value}"', shell=True)
                elif SYSTEM == "Darwin":
                    subprocess.Popen(["open", "-a", value])
                else:
                    subprocess.Popen([value])
        elif action_type == "cmd":
            subprocess.Popen(value, shell=True)
    except Exception as e:
        print(f"[ERROR] {action_type}:{value} -> {e}")

async def handler(websocket):
    print("GenaroDeck conectado desde:", websocket.remote_address)
    try:
        async for message in websocket:
            data = json.loads(message)
            if data.get("type") == "action":
                print(f"> {data.get('actionType')} -> {data.get('actionValue')}")
                execute_action(data.get("actionType"), data.get("actionValue"))
                await websocket.send(json.dumps({"type": "ack", "index": data.get("index")}))
    except websockets.exceptions.ConnectionClosed:
        print("GenaroDeck desconectado")

async def main():
    ip = get_local_ip()
    print("=" * 50)
    print("GenaroDeck Server iniciado")
    print(f"IP local de la PC: {ip}")
    print("Escuchando en ws://0.0.0.0:8765")
    print(f"Pon esta IP en la app: {ip}")
    print("=" * 50)
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())