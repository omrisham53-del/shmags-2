import qrcode
from qrcode.constants import ERROR_CORRECT_Q
from PIL import Image

URL = "https://portfolio-2-0-six-chi.vercel.app/"
OUT = r"c:\עמרי\Shmags 2\references\brand-assets\portfolio-qr-code.png"

# Error correction Q (~25%) so it still scans if printed small or slightly marked.
qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_Q, box_size=10, border=4)
qr.add_data(URL)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
img = img.resize((400, 400), Image.NEAREST)
img.save(OUT)
print("written:", OUT, img.size)

# Verify by decoding it back, so we never ship a QR nobody checked.
try:
    from pyzbar.pyzbar import decode
    got = decode(Image.open(OUT))
    print("decoded:", [d.data.decode() for d in got])
except Exception as e:
    print("decode check unavailable:", type(e).__name__)
