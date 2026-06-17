# student-rfid-scanner
Repository name: student-rfid-scanner Description: Comprehensive Student RFID Scanning System with LCD Display, SMS Notifications, and Web Dashboard 

## Teklead USB Scanner (setup)

This project supports keyboard-emulating USB barcode/QR scanners such as the Teklead/Teklead USB scanner. The scanner sends fast keystrokes followed by Enter, so the web UI treats that input as a single scanned code.

Quick setup:

- Plug the Teklead USB scanner into the computer running the browser.
- Open the dashboard at `http://localhost:5000/frontend/index.html` (or `/website`).
- Click once on the page so the dashboard has focus.
- Ensure the "Enable USB scanner (Teklead)" toggle (below the lookup input) is checked — enabled by default.
- Scan a student QR printed or shown on-screen. The scanner will send the code and the UI will automatically log attendance and play a short beep.

Configuration and tuning:

- To change timing thresholds, open the browser DevTools Console and set:

```js
localStorage.setItem('usbThreshold', '60'); // ms between keystrokes
localStorage.setItem('scanCooldown', '1400'); // ms cooldown after a scan
localStorage.setItem('hidEnabled', 'true'); // or 'false' to disable
```

- Reload the page after changing values.

Notes:

- If the scanner acts like a slow keyboard (characters arrive slowly), increase `usbThreshold`.
- If the page steals focus (typing into other inputs), use the toggle to disable HID capture while typing.


# student-qr-scanner
