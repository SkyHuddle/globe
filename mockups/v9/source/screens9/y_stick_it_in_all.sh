cd /home/user/v2/screens
for a in 0 1 2 3 4 "5 a" "5 b" 6 7; do set -- $a; python3 y_stick_it_in_$1.py $2 2>&1 | grep -v -i fontconfig; done; python3 y_stick_it_in_board.py
