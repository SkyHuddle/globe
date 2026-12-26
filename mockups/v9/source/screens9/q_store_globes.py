"""Only the screens inside store pictures 4 and 6, without the picture round them, for looking at: flock /tmp/globe.lock python3 q_store_globes.py 4|6
They are the flows' own screens, drawn by the same code as the store pictures (q_store_4b.screen, q_store_6b.screen): the finished globe, and the message with its sticker (q_sticker_toast).
The old version pieced them together from kept pictures of an earlier globe and drew the plain message."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
if __name__ == '__main__': print(getattr(__import__('q_store_%sb' % sys.argv[1]), 'screen')())
