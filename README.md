# GenaroDeck

Stream Deck personal controlado desde el móvil.

- APK nativo (Capacitor) compilado en la nube vía GitHub Actions
- Servidor Python en la PC que ejecuta las acciones
- Conexión por WiFi (LAN), USB (adb reverse) o Enlace Directo

## Compilar el APK
1. Actions → Build GenaroDeck APK → Run workflow
2. Releases → descargar `app-debug.apk`

## Servidor PC
```bash
pip install websockets pynput
python server/genarodeck_server.py
