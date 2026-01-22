import qrcode

# Change security type if needed (e.g., WPA, WPA2, WEP, nopass)
def generate_wifi_qrcode(ssid, password, security_type='WPA2', filename='wifi_qr.png'):
    try:
        if not ssid:
            raise ValueError("SSID (wifi name) cannot be empty.")
        if security_type.lower() != 'nopass' and not password:
            raise ValueError("Password is required for secured networks.")
        
        wifi_data = f"WIFI:T:{security_type};S:{ssid};P:{password};;"

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(wifi_data)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(filename)

        print(f"✅ QR code saved as {filename} in the explorer tab")

    except Exception as e:
        print(f"❌ Failed to generate QR code: {e}")

print("📶 Convert your Wi-Fi credentials into a scannable QR code")
wifi_name = input("Enter your Wi-Fi name (SSID): ").strip()
wifi_password = input("Enter your Wi-Fi password: ").strip()

# You can change the security type to 'WPA', 'WEP', or 'nopass' if needed
generate_wifi_qrcode(wifi_name, wifi_password, 'WPA2', 'wifi_qr.png')
