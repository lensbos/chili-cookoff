# 🌶️ Chili Cookoff Scorecard App

A mobile-first Flask web app for judging chili cookoffs with real-time leaderboard updates.

## 📁 Project Structure

```
chili-cookoff/
├── app.py                  # Flask backend
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/
│   ├── index.html         # Judge scoring interface
│   └── admin.html         # Admin dashboard
└── scores.json            # Data storage (auto-generated)
```

## 🚀 Quick Start

### 1. Create the project structure

```bash
mkdir chili-cookoff
cd chili-cookoff
mkdir templates
```

### 2. Download all the files

Download these artifacts from Claude and place them in the correct locations:
- `app.py` → root directory
- `requirements.txt` → root directory
- `index.html` → templates/ directory
- `admin.html` → templates/ directory

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install Flask==3.0.0 Werkzeug==3.0.1
```

### 4. Run the app

```bash
python app.py
```

The app will start on `http://localhost:5000`

## 📱 Using the App

### For Judges
1. Open `http://your-ip-address:5000` on your phone
2. Enter your name
3. Use sliders to score each category (0-10)
4. Select heat level
5. Navigate between teams with Previous/Next buttons
6. Scores auto-save every 30 seconds
7. View your leaderboard by tapping the 📊 icon

### For Admin/Host
1. Open `http://your-ip-address:5000/admin` on any device
2. View real-time aggregated leaderboard
3. See all judges and their progress
4. Dashboard auto-refreshes every 5 seconds

## 🏠 Local Network Access

To allow judges to access the app from their phones:

1. Find your computer's IP address:
   - **Mac/Linux**: `ifconfig | grep inet`
   - **Windows**: `ipconfig`
   
2. Share this URL with judges: `http://YOUR-IP:5000`
   - Example: `http://192.168.1.100:5000`

3. Make sure all devices are on the same WiFi network

## 📲 Add to iPhone Home Screen

For the full "app" experience:

1. Open the URL in Safari
2. Tap the Share button
3. Select "Add to Home Screen"
4. Now it opens like a native app!

## 🎯 Features

- **Mobile-First Design** - Optimized for phone screens
- **Slider Controls** - Smooth 0-10 scoring with half-points
- **Auto-Save** - Scores saved every 30 seconds + manual save
- **Progress Tracking** - See how many teams you've completed
- **Heat Levels** - From 😊 Mild to ☠️ Toxic
- **Real-Time Leaderboard** - Admin sees live aggregated results
- **Multiple Judges** - Each judge has their own scoring profile
- **Weighted Scoring** - Flavor counts 2x

## 🔧 Customization

### Change number of teams
Edit `totalTeams` in both HTML files (currently set to 12)

### Modify categories
Edit the `categories` array in `index.html` and `app.py`

### Adjust auto-save interval
Change `30000` (30 seconds) in `index.html`

### Change admin refresh rate
Change `5000` (5 seconds) in `admin.html`

## 🌐 Production Deployment

For deploying to the internet (not just local network):

### Option 1: Railway
```bash
# Install Railway CLI
npm install -g railway

# Login and deploy
railway login
railway init
railway up
```

### Option 2: Render
1. Create account at render.com
2. Connect your GitHub repo
3. Deploy as Web Service

### Option 3: Heroku
```bash
# Install Heroku CLI and login
heroku login
heroku create your-chili-app
git push heroku main
```

### Production Checklist
- [ ] Change `SECRET_KEY` in app.py
- [ ] Use a proper database (PostgreSQL, SQLite)
- [ ] Add authentication for admin page
- [ ] Enable HTTPS/SSL
- [ ] Set up proper error logging

## 📊 Data Storage

Currently uses `scores.json` file for simplicity. Structure:
```json
{
  "Judge Name": {
    "scores": {
      "1": {
        "Flavor": 8.5,
        "Texture": 7.0,
        "heatLevel": "Hot"
      }
    },
    "timestamp": "2024-11-09T12:30:00"
  }
}
```

## 🐛 Troubleshooting

**Can't access from phone?**
- Ensure both devices on same WiFi
- Check firewall isn't blocking port 5000
- Try your computer's IP address instead of localhost

**Scores not saving?**
- Check browser console for errors
- Ensure `scores.json` is writable
- Verify judge name is entered

**Admin dashboard empty?**
- Wait a few seconds for auto-refresh
- Check that judges have submitted scores
- Refresh the page manually

## 📝 License

Free to use for your chili cookoff! 🌶️

---

Made with ❤️ and lots of hot sauce
