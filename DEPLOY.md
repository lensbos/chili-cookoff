# Deployment Guide - Render.com

## Quick Start

### 1. Push to GitHub

Create a new repository on GitHub and push your code:

```bash
# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/chili-cookoff.git

# Push to GitHub
git push -u origin main
```

### 2. Deploy on Render.com

1. **Sign up / Log in** to [Render.com](https://render.com)

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub account if not already connected
   - Select your `chili-cookoff` repository

3. **Configure the Service**
   - **Name**: `chili-cookoff` (or your preferred name)
   - **Region**: Choose closest to your location
   - **Branch**: `main`
   - **Root Directory**: (leave blank)
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

4. **Add Environment Variables**
   Click "Advanced" → "Add Environment Variable":

   - **SECRET_KEY**: Generate a random secret key (e.g., run `python -c "import secrets; print(secrets.token_hex(32))"`)
   - **ADMIN_PASSWORD**: Set your admin password (default: `chili2025`)

   Example:
   ```
   SECRET_KEY = a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
   ADMIN_PASSWORD = mySecurePassword123
   ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment to complete
   - Your app will be live at `https://your-app-name.onrender.com`

### 3. Access Your App

- **Judge Scoring**: `https://your-app-name.onrender.com/`
- **Admin Dashboard**: `https://your-app-name.onrender.com/admin`

### 4. Generate QR Codes

Use any QR code generator to create codes for your URL:
- [QR Code Generator](https://www.qr-code-generator.com/)
- [QRCode Monkey](https://www.qrcode-monkey.com/)

Print these QR codes for judges to scan and access the scoring app instantly!

## Important Notes

### Data Persistence

Render's free tier uses ephemeral storage - your data files (`scores.json`, `config.json`) will reset if the service restarts. For production use:

1. **Upgrade to Paid Plan** for persistent disk storage, OR
2. **Use a Database** (PostgreSQL, MongoDB) for permanent storage

### Free Tier Limitations

- Service spins down after 15 minutes of inactivity
- First request after spin-down takes ~30 seconds to wake up
- Good for events/one-time use, but paid tier recommended for frequent use

### Configuration Before Event

1. Log into admin dashboard: `https://your-app-name.onrender.com/admin`
2. Use password you set in `ADMIN_PASSWORD` environment variable
3. Click "⚙️ Settings" to configure:
   - Event title (e.g., "Annual Chili Championship 2025")
   - Number of teams competing

## Troubleshooting

**App won't start?**
- Check Render logs: Dashboard → Your Service → "Logs"
- Verify environment variables are set correctly

**Can't log into admin?**
- Check `ADMIN_PASSWORD` environment variable
- Default is `chili2025` if not set

**Scores disappearing?**
- Free tier doesn't persist data on restarts
- Consider upgrading to paid plan with persistent disk

## Alternative: Keep It Running

To prevent free tier spin-down during your event:
- Use [Uptime Robot](https://uptimerobot.com/) to ping your app every 5 minutes
- Or upgrade to paid tier ($7/month)

## Need Help?

Visit [Render Docs](https://render.com/docs) for more detailed deployment guides.
