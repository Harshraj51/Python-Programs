import qrcode

img = qrcode.make('https://www.example.com')
# Save the QR code as an image file
img.save('myQRCode.png')
# Display the QR code image
img.show()
