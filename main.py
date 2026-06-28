from PIL import Image
from PIL import ImageFilter
from PIL import ImageEnhance

with Image.open('original.jpg') as pic_original:
    print('Image is open\nSize:', pic_original.size)
    print('Format:', pic_original.format)
    print('Type:', pic_original.mode)
    pic_original.show()

    pic_gray = pic_original.convert('L')
    pic_gray.save('gray.jpg')
    print('Image is open\nSize:', pic_gray.size)
    print('Format:', pic_gray.format)
    print('Type:', pic_gray.mode)
    pic_gray.show()

    pic_blur = pic_original.filter(ImageFilter.BLUR)
    pic_blur.save('blur.jpg')
    print('Image is open\nSize:', pic_blur.size)
    print('Format:', pic_blur.format)
    print('Type:', pic_blur.mode)
    pic_blur.show()

    pic_up = pic_original.transpose(Image.ROTATE_180)
    pic_up.save('up.jpg')
    pic_up.show()

    pic_Mirror = pic_original.transpose(Image.FLIP_LEFT_RIGHT)
    pic_Mirror.save('mirror.jpg')
    pic_Mirror.show()

    pic_contrast = ImageEnhance.Contrast(pic_original)
    pic_contrast = pic_contrast.enhance(1.5)
    pic_contrast.save('contr.jpg')
    pic_contrast.show()
