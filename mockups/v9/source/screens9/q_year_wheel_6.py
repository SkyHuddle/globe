"""6 Closed: exactly the home screen. Copied, never drawn, so it cannot drift."""
import shutil, filecmp
A, B = '/mnt/project-files/mockups/v9/map-tab/01-home.png', '/mnt/project-files/mockups/v9/year-wheel/06-closing.png'
shutil.copyfile(A, B); assert filecmp.cmp(A, B, shallow=False); print('06-closing.png, identical to map-tab/01-home.png')
