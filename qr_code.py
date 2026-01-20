# 18.01.26 
# Codedex 
# Generate a QR code using Python

# imports
import qrcode

# creating the qr code..
# store youtube url into website_link var
website_link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'

# create qr code
qr = qrcode.QRCode(version = 1, box_size = 5, border = 5)

# add data (url link) to qr code 
qr.add_data(website_link)
qr.make()       #generates qr code

# save qr code in img pillow object
img = qr.make_image(fill_color = 'black', back_color = 'white')

# store and save file
img.save('youtube_qr.png')


