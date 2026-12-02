"""Make a brand-coloured QR code for the published page.
Usage: python make_qr.py https://example.github.io/fajwa-register/
Needs: pip install segno
"""
import sys
import segno

url = sys.argv[1]
qr = segno.make(url, error="h")
qr.save("qr-fajwa.png", scale=20, border=3, dark="#00078D", light="#F9F8F5")
qr.save("qr-fajwa.svg", scale=10, border=3, dark="#00078D", light="#F9F8F5")
print("QR ->", url)
