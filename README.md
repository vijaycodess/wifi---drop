WiFi Drop

Send files between your phone and PC over WiFi. Files go straight from one device to the other on your home network.

Files
server.py: runs on your PC and receives files. Needs Python 3.
index.html: the page you open in the browser.
web/: an online version for Vercel (optional).
Start it on your PC
Put server.py and index.html in the same folder.
Open the folder, click the address bar, type cmd, and press Enter.
Run python server.py.
Note the address on the "On phones/others" line, for example http://192.168.1.6:8000.

Keep that window open while you use it.

Use it from your phone
Connect the phone to the same WiFi as the PC, and turn off mobile data.
Open the address in your browser.
Tap Choose files, pick what to send, and wait for Saved.
Keep the screen on until the upload finishes.
Use it from your PC

Open http://localhost:8000 and drag files onto the page.

Getting files

Received files show in the list on the page. Tap Download to save one. They're also saved in the received folder next to server.py.

Speed

Speed depends on your WiFi:

Weak or 2.4 GHz WiFi: about 3 to 4 MB/s. A 5 GB file takes about 20 to 25 minutes.
Good 5 GHz WiFi near the router: about 15 to 30 MB/s. A 5 GB file takes about 3 to 6 minutes.
Limits
Up to 5 GB per file.
No password, so only use it on a network you trust.
If something goes wrong
Phone can't open the address: Check both devices are on the same WiFi. Allow Python through Windows Firewall.
"Connection lost": Keep the phone screen on, turn off battery saver, and stay near the router.
