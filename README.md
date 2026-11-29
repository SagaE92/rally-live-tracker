# Rally Live Tracker

Simple GPS location sharing between an Android phone (track page) and a PC (view page).

## Files
- `public/index.html` — starting page
- `public/track.html` — Android GPS tracking page (uses browser geolocation)
- `public/view.html` — PC live map (Leaflet + OpenStreetMap)
- `backend.py` — simple Flask server that relays positions

## Quick start

1. Install Python dependencies:
   ```bash
   pip install flask flask-cors
   ```
2. Run the backend:
   ```bash
   python backend.py
   ```
3. Open `public/track.html` on your phone (or via a local server) and start tracking.
4. Open `public/view.html` on a PC to see the live position.

### Notes
- Change the Backend URL in both pages if you host the Python server somewhere else (e.g. Render, Railway).
- GitHub Pages can host the HTML files for free once enabled, but the Python backend needs a separate host.

## Original package
You have a custom version with additional JS/CSS files. Paste the contents here and we can replace the starter files with yours.
