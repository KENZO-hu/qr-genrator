import qrcode
data = input("enter ur url for qr code: ")
qr=qrcode.QRcode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,

)
qr.add_data(data)
qr.make(fit=True)

img=qr.make_image(fill_color="black", back_color="white")
img.save("qrcode.png")
print("qr code generated")