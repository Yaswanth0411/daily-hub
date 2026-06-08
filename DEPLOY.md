# Deploy Daily Hub to the Cloud (5 minutes)

## One-command deploy

Open PowerShell in your project folder and run:

```powershell
cd c:\Users\ranga\things-to-do
powershell -ExecutionPolicy Bypass -File scripts\deploy.ps1
```

This will:
1. Log you into GitHub (browser opens — click Authorize)
2. Create a repo called `daily-hub` and push your code
3. Show you the Render link to finish deploy

---

## Finish on Render (one time)

1. Open: https://dashboard.render.com/select-repo?type=blueprint
2. Sign up / log in (free)
3. Connect GitHub → select **daily-hub** repo
4. Click **Apply** — wait ~5 minutes

Your live URL: `https://my-daily-hub.onrender.com`

---

## After first deploy

In Render → your service → **Environment**, add:

| Key | Value |
|-----|-------|
| `CSRF_TRUSTED_ORIGINS` | `https://my-daily-hub.onrender.com` |

(use your real URL)

### Keep your data forever (recommended)

Free Render resets SQLite on redeploy. Add a free database:

1. Sign up at https://neon.tech
2. Create a project → copy the connection string
3. In Render Environment, add:

| Key | Value |
|-----|-------|
| `DATABASE_URL` | `postgresql://...` (your Neon URL) |

4. Click **Manual Deploy** → Deploy latest commit

---

## Install on your phone

1. Open your Render URL on your phone
2. **Android:** Chrome → Install app
3. **iPhone:** Safari → Share → Add to Home Screen

Works 24/7 — no PC needed.

---

## Already running locally?

Your PC also runs the app at:
- http://127.0.0.1:8000
- http://192.168.1.3:8000 (phone, same Wi-Fi)

Cloud deploy is for access **away from home**.
