import segno

def qr(data, filename, scale=10):
    try:
        qr = segno.make(data)
        qr.save(filename, scale=scale)
        print(f"QR code created: {filename}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

qr("https://github.com/OzgurOzturk7", "qr.png")