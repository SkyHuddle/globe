"""First launch 8, some days later: the photo offer. A copy, byte for byte, of the photo agent's picture, so the two can never drift. Run it again whenever photos/01 changes."""
import shutil
V = '/mnt/project-files/mockups/v9/'
if __name__ == '__main__': shutil.copyfile(V + 'photos/01-offer.png', V + 'first-launch/08-photos-later.png'); print('copied')
