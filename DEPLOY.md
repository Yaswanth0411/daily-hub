# Deploy Your Daily Hub — Use It Like an App

Django always needs a server, but it does **not** have to be your PC.
Deploy once to the cloud → open from any device → install to home screen.

---

## Option A: Render (free, recommended)

### 1. Push code to GitHub

```powershell
cd c:\Users\ranga\things-to-do
git init
git add .
git commit -m "Prepare daily hub for deployment"
```

Create a repo on [github.com](https://github.com), then:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/things-to-do.git
git branch -M main
git push -u origin main
```

### 2. Deploy on Render

1. Go to [render.com](https://render.com) → Sign up (free)
2. **New** → **Blueprint** → connect your GitHub repo
3. Render reads `render.yaml` automatically
4. Click **Apply** — wait ~5 minutes for build

You'll get a URL like: `https://my-daily-hub.onrender.com`

### 3. Fix CSRF after first deploy

In Render dashboard → your service → **Environment**:

| Key | Value |
|-----|-------|
| `CSRF_TRUSTED_ORIGINS` | `https://my-daily-hub.onrender.com` |

(Use your actual URL)

### 4. Keep your data (important)

Render's free tier resets SQLite on redeploy. For permanent data, add a free PostgreSQL database:

1. Create account at [neon.tech](https://neon.tech) (free)
2. Create a database → copy the connection string
3. In Render Environment, add:

| Key | Value |
|-----|-------|
| `DATABASE_URL` | `postgresql://...` (your Neon URL) |

Redeploy. Your tasks and history will persist.

---

## Option B: PythonAnywhere (free, persistent SQLite)

Best if you want zero database setup — SQLite persists on PythonAnywhere.

1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload your project or clone from GitHub
3. Create a virtualenv, `pip install -r requirements.txt`
4. Set up a Web app → Manual configuration → WSGI points to `config.wsgi`
5. Run `python manage.py collectstatic` and `migrate`

Your URL: `https://YOUR_USERNAME.pythonanywhere.com`

---

## Install as an app on your phone

Once deployed, open your live URL on your phone:

### Android (Chrome)
1. Open `https://your-app.onrender.com`
2. Tap menu (⋮) → **Install app** or **Add to Home screen**
3. App icon appears on home screen — opens fullscreen like a native app

### iPhone (Safari)
1. Open your URL in Safari
2. Tap Share (□↑) → **Add to Home Screen**
3. Tap **Add**

You now have a personal app — no `runserver` needed on your PC.

---

## Daily use after deploy

| Before (local) | After (deployed) |
|----------------|------------------|
| `python manage.py runserver` | Just open your URL |
| `http://127.0.0.1:8000` | `https://my-daily-hub.onrender.com` |
| PC must be on | Works 24/7 from phone/laptop |

---

## Local development (optional)

You can still develop locally anytime:

```powershell
cd c:\Users\ranga\things-to-do
pip install -r requirements.txt
python manage.py runserver
```

Local dev uses SQLite automatically. Production uses `DATABASE_URL` if set.
