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

### `.gitignore`
node_modules/
android/
.idea/
*.iml
.DS_Store
pycache/
*.pyc


---

## ✅ Checklist antes de lanzar el workflow

1. Repo creado en GitHub (`genarodeck`).
2. **Settings → Actions → General → Workflow permissions → Read and write permissions → Save**.
3. Los 5 archivos existen con las rutas exactas (ojo con mayúsculas y la barra `/` en el nombre al crear).
4. `www/index.html` pegado completo (sin cortar el `</html>` final).
5. Ir a **Actions → Build GenaroDeck APK → Run workflow**.
6. Esperar ~4–5 min → **Releases** → descargar `app-debug.apk`.

Si algún archivo queda mal nombrado (por ejemplo `index.html` en la raíz en vez de `www/`), el workflow fallará en `cap sync`. Avísame con el error y lo corregimos.
