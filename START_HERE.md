# Daily Hub — Your App Is Running

## Open it now

| Device | URL |
|--------|-----|
| **This PC** | http://127.0.0.1:8000 |
| **Phone** (same Wi-Fi) | http://192.168.1.3:8000 |

The app starts **automatically** every time you log in to Windows.

---

## Install on your phone (use like a real app)

1. Connect phone to the **same Wi-Fi** as this PC
2. Open **http://192.168.1.3:8000** in your browser
3. **Android:** Chrome menu → **Install app** / Add to Home screen
4. **iPhone:** Safari → Share → **Add to Home Screen**

You now have an app icon on your home screen.

---

## Your daily routine

1. **Home** — morning check-in, see stats
2. **Today** — check off tasks, log study time
3. **Pomodoro** — 25 min focus sessions
4. **Weekly** — track restrictions (movies, etc.)
5. **Settings** — edit your name, tasks, limits

---

## Controls

| Action | How |
|--------|-----|
| Start manually | `powershell -File scripts\start_app.ps1` |
| Stop server | Close the hidden PowerShell window or Task Manager |
| Disable auto-start | Win+R → `shell:startup` → delete "Daily Hub" |
| Re-enable auto-start | `powershell -File scripts\install_autostart.ps1` |

---

## Use away from home (cloud, 24/7)

Your PC must be on for the local URLs above. For access anywhere:

1. Push to GitHub (see DEPLOY.md)
2. Deploy free on Render.com (~10 min)
3. Install that URL to your phone home screen

---

## First-time setup

1. Open http://127.0.0.1:8000
2. Go to **Settings** → set your name and app title
3. Add your daily tasks and weekly restrictions
4. Bookmark or install on phone
