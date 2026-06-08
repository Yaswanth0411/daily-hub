# Daily Hub — Ready to Use

## Your app URLs (same Wi-Fi)

| Device | URL |
|--------|-----|
| This PC | http://127.0.0.1:8000 |
| Phone / tablet | http://192.168.1.3:8000 |

## Install on your phone (like a real app)

1. Open **http://192.168.1.3:8000** on your phone (must be on same Wi-Fi)
2. **Android:** Chrome menu → Install app / Add to Home screen
3. **iPhone:** Safari → Share → Add to Home Screen

## Auto-start (already set up)

Daily Hub starts automatically when you log in to Windows.
No need to run `python manage.py runserver` anymore.

To disable: Win+R → `shell:startup` → delete "Daily Hub"

## Manual start (if needed)

```powershell
cd c:\Users\ranga\things-to-do
powershell -File scripts\start_app.ps1
```

## Cloud deploy (24/7, works away from home)

See **DEPLOY.md** for Render + GitHub setup (~10 minutes).
