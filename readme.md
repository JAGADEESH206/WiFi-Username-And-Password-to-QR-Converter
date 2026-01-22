
## Project summary  
This tool converts your Wi-Fi network credentials into a scannable QR code. Just enter your network name (SSID), password, and security type (WPA, WPA2, WEP, or nopass), and the tool generates a QR image that can be scanned to connect to Wi-Fi—no typing required!

## Skills required
- Basic Python  
- QR code generation with the `qrcode` library  
- Simple input validation and string formatting

## Recommended Course
- [Programiz Practice Python Basics](https://programiz.pro/course/practice-python-basics)  

You can see the code of the project in the `main.py` file.

## Instructions
- Clone the project.  
  Click the “Share” button in the top-right corner of the page, you’ll find the “Clone Playground” option there.
- Install the required library:
  ```bash
  pip install qrcode[pil]
- Run `main.py`
- Enter youe Wi-Fi name and password when prompted.
- A file named wifi_qr.png will be generated with your QR code.
