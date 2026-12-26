"""4: a sticker turned over. Since the owner chose "one photo behind each sticker" this is sticker-photo/04-with-photo.png, byte for byte: Portugal,
your photo cut to the sticker's own outline. Drawn by q_sticker_photo_4.py. (The all-paper back of before: q_passport_4.py.bak-round3.)"""
import shutil, sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
A, B = '/mnt/project-files/mockups/v9/sticker-photo/04-with-photo.png', '/mnt/project-files/mockups/v9/passport/04-turned-over.png'
if __name__ == '__main__':
    from q_sticker_photo_4 import page
    page('portugal', 'tram', '04-with-photo.png'); shutil.copyfile(A, B); assert open(A, 'rb').read() == open(B, 'rb').read(); print(B)
