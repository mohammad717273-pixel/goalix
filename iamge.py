from PIL import Image, ImageFilter
imag=Image.open('image/nod.jpg')
blu=imag.filter(ImageFilter.GaussianBlur(radius=15))
blu.save('image/nod2.jpg')

