"""Draw every current screen again, one at a time, boards last.   python3 x_render_all.py [word in the script's name ...]
x_ scripts replace the w_ scripts of the same name. Prints one line per script; full output in out/v7/render_all.log."""
import subprocess, sys, time, os
A = {'w_first_launch_3.py': [[], ['b']], 'w_stick_it_in_5.py': [['a'], ['b']]}
flows = dict(map_tab=7, pull_a_pin=8, year_wheel=8, first_launch=8, tiles_else=4, places_list=5, places_open=5, passport=6, stick_it_in=5)
J = []
for f, n in flows.items(): J += [f'{f}_{i}.py' for i in range(0 if f in ('stick_it_in', 'places_list') else 1, n + 1)]
J += [f'{f}_board.py' for f in ('first_launch', 'map_tab', 'pull_a_pin', 'year_wheel', 'passport', 'stick_it_in', 'places_list', 'places_open', 'tiles_else', 'app')]
here = os.path.dirname(os.path.abspath(__file__)); log = open('/home/user/v2/out/v7/render_all.log', 'a')
for j in J:
    if sys.argv[1:] and not any(w in j for w in sys.argv[1:]): continue
    name = 'x_' + j if os.path.exists(f'{here}/x_{j}') else 'w_' + j
    for a in A.get(name, [[]]):
        t = time.time(); r = subprocess.run([sys.executable, name, *a], cwd=here, capture_output=True, text=True); out = r.stdout + r.stderr; log.write(f'=== {name} {a} exit {r.returncode}\n{out}\n'); log.flush()
        warn = [l.strip() for l in out.splitlines() if 'TOO' in l or 'NEAR' in l or 'Error' in l]
        print('ok  ' if r.returncode == 0 else 'FAIL', name, *a, f'{time.time() - t:.0f}s', *warn, flush=True)
