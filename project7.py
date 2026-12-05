import tkinter as tk
from collections import deque

# official bart colors
RED, YEL, ORG = '#ED1C24', '#FFE800', '#F7931D'
GRN, BLU, NVY = '#4DB848', '#0099D8', '#00539B'
BAY, BG = '#D4F1F9', '#F7F9FA'

# all 48 mainline bart stations
stations = {
    'Antioch': (840, 60), 'Pittsburg Center': (785, 60), 'Pittsburg/Bay Point': (730, 60),
    'North Concord': (675, 85), 'Concord': (640, 115), 'Pleasant Hill': (605, 145),
    'Walnut Creek': (570, 175), 'Lafayette': (525, 200), 'Orinda': (480, 220),
    'Rockridge': (435, 240), 'Richmond': (350, 50), 'El Cerrito del Norte': (350, 85),
    'El Cerrito Plaza': (350, 120), 'North Berkeley': (350, 155), 'Downtown Berkeley': (350, 190),
    'Ashby': (350, 225), 'MacArthur': (375, 260), '19th St Oakland': (375, 295),
    '12th St Oakland': (375, 330), 'Lake Merritt': (425, 365), 'Fruitvale': (460, 395),
    'Coliseum': (495, 425), 'San Leandro': (530, 455), 'Bay Fair': (565, 485),
    'Castro Valley': (665, 485), 'West Dublin/Pleasanton': (750, 485), 'Dublin/Pleasanton': (835, 485),
    'Hayward': (595, 520), 'South Hayward': (625, 550), 'Union City': (655, 580),
    'Fremont': (680, 605), 'Warm Springs': (705, 630), 'Milpitas': (725, 655),
    'Berryessa/North San Jose': (745, 680), 'Embarcadero': (255, 345), 'Montgomery St': (235, 365),
    'Powell St': (215, 385), 'Civic Center': (195, 405), '16th St Mission': (175, 435),
    '24th St Mission': (175, 465), 'Glen Park': (160, 495), 'Balboa Park': (145, 525),
    'Daly City': (130, 555), 'Colma': (130, 585), 'South San Francisco': (130, 615),
    'San Bruno': (130, 645), 'Millbrae': (130, 680)
}

# the 5 bart routes
lines = {
    'Red': ['Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley', 'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland', 'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission', '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma', 'South San Francisco', 'San Bruno', 'Millbrae'],
    'Yellow': ['Antioch', 'Pittsburg Center', 'Pittsburg/Bay Point', 'North Concord', 'Concord', 'Pleasant Hill', 'Walnut Creek', 'Lafayette', 'Orinda', 'Rockridge', 'MacArthur', '19th St Oakland', '12th St Oakland', 'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission', '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma', 'South San Francisco', 'San Bruno', 'Millbrae'],
    'Orange': ['Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley', 'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland', 'Lake Merritt', 'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair', 'Hayward', 'South Hayward', 'Union City', 'Fremont', 'Warm Springs', 'Milpitas', 'Berryessa/North San Jose'],
    'Green': ['Daly City', 'Balboa Park', 'Glen Park', '24th St Mission', '16th St Mission', 'Civic Center', 'Powell St', 'Montgomery St', 'Embarcadero', 'Lake Merritt', 'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair', 'Hayward', 'South Hayward', 'Union City', 'Fremont', 'Warm Springs', 'Milpitas', 'Berryessa/North San Jose'],
    'Blue': ['Daly City', 'Balboa Park', 'Glen Park', '24th St Mission', '16th St Mission', 'Civic Center', 'Powell St', 'Montgomery St', 'Embarcadero', 'Lake Merritt', 'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair', 'Castro Valley', 'West Dublin/Pleasanton', 'Dublin/Pleasanton']
}

colors = {'Red': RED, 'Yellow': YEL, 'Orange': ORG, 'Green': GRN, 'Blue': BLU}

# build station connection graph
graph = {s: [] for s in stations}
for sl in lines.values():
    for i in range(len(sl)-1):
        a, b = sl[i], sl[i+1]
        if b not in graph[a]:
            graph[a].append(b)
        if a not in graph[b]:
            graph[b].append(a)

# find shortest path between stations


def find_path(start, stop):
    if start == stop:
        return [start]
    q, vis = deque([[start]]), {start}
    while q:
        path = q.popleft()
        if path[-1] == stop:
            return path
        for nb in graph[path[-1]]:
            if nb not in vis:
                vis.add(nb)
                q.append(path + [nb])
    return []

# draw all 5 colored train tracks


def draw_tracks():
    segs = {}
    for ln, sl in lines.items():
        for i in range(len(sl)-1):
            p = tuple(sorted((sl[i], sl[i+1])))
            segs.setdefault(p, [])
            if ln not in segs[p]:
                segs[p].append(ln)
    order = ['Red', 'Yellow', 'Orange', 'Green', 'Blue']
    for (s1, s2), act in segs.items():
        act.sort(key=order.index)
        x1, y1 = stations[s1]
        x2, y2 = stations[s2]
        dx, dy = x2 - x1, y2 - y1
        ln = (dx*dx + dy*dy)**0.5
        if not ln:
            continue
        px, py = -dy/ln, dx/ln
        bay = {s1, s2} in ({'12th St Oakland', 'Embarcadero'}, {
                           'Lake Merritt', 'Embarcadero'})
        for idx, name in enumerate(act):
            sh = (idx - (len(act)-1)/2.0) * 3.5
            c.create_line(x1+px*sh, y1+py*sh, x2+px*sh, y2+py*sh,
                          fill=colors[name], width=3, dash=(6, 3) if bay else None, capstyle=tk.ROUND)

# highlight route on map


def draw_route(path):
    c.delete('route')
    if len(path) < 2:
        return
    pts = [v for s in path for v in stations[s]]
    c.create_line(*pts, fill='#00E676', width=5,
                  capstyle=tk.ROUND, joinstyle=tk.ROUND, tags='route')
    sx, sy = stations[path[0]]
    ex, ey = stations[path[-1]]
    c.create_oval(sx-8, sy-8, sx+8, sy+8,
                  outline='#00C853', width=3, tags='route')
    c.create_oval(ex-8, ey-8, ex+8, ey+8,
                  outline='#D50000', width=3, tags='route')

# caluculate fare and update display


def calculate():
    a, b = start_var.get(), stop_var.get()
    if not a or not b:
        fare_lbl.configure(
            text='Select Start & Stop stations (or click dots on the map)')
        return
    path = find_path(a, b)
    stops = max(0, len(path) - 1)
    sf = {'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission', '24th St Mission',
          'Glen Park', 'Balboa Park', 'Daly City', 'Colma', 'South San Francisco', 'San Bruno', 'Millbrae'}
    fare = 0.0 if not stops else 2.30 + stops * \
        0.55 + (1.50 if (a in sf) != (b in sf) else 0)
    fare_lbl.configure(
        text=f'{a}  ->  {b}   |   BART FARE: ${fare:.2f} ({stops} stops)')
    draw_route(path)

# handle map station clicks


def on_click(stn):
    if not start_var.get() or (start_var.get() and stop_var.get()):
        start_var.set(stn)
        stop_var.set('')
        c.delete('route')
        sx, sy = stations[stn]
        c.create_oval(sx-8, sy-8, sx+8, sy+8,
                      outline='#00C853', width=3, tags='route')
        fare_lbl.configure(
            text=f'Start: {stn}  ->  Click a destination station')
    else:
        stop_var.set(stn)
        calculate()

# reset map and dropdowns


def clear_all():
    start_var.set('')
    stop_var.set('')
    c.delete('route')
    fare_lbl.configure(
        text='Select Start & Stop stations (or click dots on the map)')


# setup main widow and controls
win = tk.Tk()
win.title("BART Map")
win.geometry("980x810")
win.resizable(False, False)

top = tk.Frame(win, bg=NVY, pady=8)
top.pack(fill=tk.X)
start_var, stop_var = tk.StringVar(), tk.StringVar()
names = sorted(stations)

tk.Label(top, text="Start:", bg=NVY, fg="white", font=(
    "Arial", 11, "bold")).pack(side=tk.LEFT, padx=(12, 4))
m1 = tk.OptionMenu(top, start_var, *names)
m1.config(width=20)
m1.pack(side=tk.LEFT, padx=4)

tk.Label(top, text="Stop:", bg=NVY, fg="white", font=(
    "Arial", 11, "bold")).pack(side=tk.LEFT, padx=(12, 4))
m2 = tk.OptionMenu(top, stop_var, *names)
m2.config(width=20)
m2.pack(side=tk.LEFT, padx=4)

tk.Button(top, text="Calculate Fare", command=calculate, font=(
    "Arial", 11, "bold")).pack(side=tk.LEFT, padx=(12, 4))
tk.Button(top, text="Clear", command=clear_all,
          font=("Arial", 11)).pack(side=tk.LEFT, padx=4)

fare_lbl = tk.Label(win, text="Select Start & Stop stations (or click dots on the map)",
                    bg="#E8EEF5", fg=NVY, font=("Arial", 12, "bold"), pady=6)
fare_lbl.pack(fill=tk.X)

c = tk.Canvas(win, width=980, height=720, bg=BG, highlightthickness=0)
c.pack()
c.create_polygon(180, 0, 420, 0, 340, 260, 440, 450, 680, 720,
                 320, 720, 220, 460, 140, 340, fill=BAY, outline='')
draw_tracks()

# place station dots and labels
above = {'Antioch', 'Pittsburg Center', 'Pittsburg/Bay Point',
         'Castro Valley', 'West Dublin/Pleasanton', 'Dublin/Pleasanton'}
left = {'Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley', 'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland', 'Embarcadero',
        'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission', '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma', 'South San Francisco', 'San Bruno', 'Millbrae'}

for stn, (x, y) in stations.items():
    dot = c.create_oval(x-4.5, y-4.5, x+4.5, y+4.5,
                        fill='white', outline='#222', width=1.8)
    c.tag_bind(dot, '<Button-1>', lambda e, s=stn: on_click(s))
    lx, ly, anc = (x, y-12, tk.S) if stn in above else ((x-9,
                                                         y, tk.E) if stn in left else (x+9, y, tk.W))
    lbl = c.create_text(lx, ly, text=stn, font=(
        'Arial', 8, 'bold'), fill='#1A1A1A', anchor=anc)
    c.tag_bind(lbl, '<Button-1>', lambda e, s=stn: on_click(s))

win.mainloop()
