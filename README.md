WiFi Drop

Send files between your phone and PC over WiFi. 
# WiFi Drop

Send files between a phone and PC over WiFi.

## Requirements

- Windows PC with Python 3 installed. Download it from python.org.
- Phone on the same WiFi as the PC, with mobile data turned off.
- Two files: `server.py` and `index.html`. Download them from this repo and save them in the same folder, such as `Desktop\wifi-drop`.

## Start the server

1. Open the folder with the two files.
2. Click the address bar, type `cmd`, and press Enter.
3. Type `python server.py` and press Enter.
4. The window shows two addresses. Use the one labelled "On phones/others", for example `http://192.168.1.6:8000`.

Keep this window open while you use the app.

## Speed

The app is limited by your WiFi speed, not by the app itself.

| WiFi | Speed | 5 GB takes |
|---|---|---|
| 2.4 GHz or weak signal | about 3 to 4 MB/s | 20 to 25 minutes |
| 5 GHz, close to the router | about 15 to 30 MB/s | 3 to 6 minutes |

To get the fastest speed, use 5 GHz WiFi and keep the phone near the router.