
import qrcode

def generate_wifi_qr():
    print("===== WIFI QR CODE GENERATOR =====")

    wifi_name = input("Enter Wi-Fi name (SSID): ")
    password = input("Enter Wi-Fi password: ")

    security = input("Security type (WPA or WEP): ").upper()

    if security not in ["WPA", "WEP"]:
        print("Invalid security type!")
        return

    wifi_data = f"WIFI:T:{security};S:{wifi_name};P:{password};;"

    qr = qrcode.make(wifi_data)

    filename = "wifi_qr_code.png"
    qr.save(filename)

    print("\nQR Code generated successfully!")
    print("Saved as:", filename)
    print("Scan this QR code to connect to Wi-Fi.")

generate_wifi_qr()
