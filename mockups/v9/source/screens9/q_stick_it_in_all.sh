cd /home/user/v2/screens9
for a in 0 1 2 3 4 "5 a" "5 b" 6 7; do set -- $a; python3 q_stick_it_in_$1.py $2 2>&1 | grep -v -i fontconfig; done
for a in q_passport_6 q_passport_7; do python3 $a.py 2>&1 | grep -v -i fontconfig; done
