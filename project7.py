import tkinter as tk
from collections import deque

# Official BART Line Colors
BART_RED = '#ED1C24'
BART_YELLOW = '#FFE800'
BART_ORANGE = '#F7931D'
BART_GREEN = '#4DB848'
BART_BLUE = '#0099D8'
BART_NAVY = '#00539B'
BAY_WATER = '#D4F1F9'
LAND_BG = '#F7F9FA'

# All 48 Mainline BART Stations mapped to (x, y) coordinates
stations = {
    # Yellow Line Northeast Branch (Antioch -> Oakland)
    'Antioch': (840, 60),
    'Pittsburg Center': (785, 60),
    'Pittsburg/Bay Point': (730, 60),
    'North Concord': (675, 85),
    'Concord': (640, 115),
    'Pleasant Hill': (605, 145),
    'Walnut Creek': (570, 175),
    'Lafayette': (525, 200),
    'Orinda': (480, 220),
    'Rockridge': (435, 240),

    # Red & Orange North Branch (Richmond -> MacArthur)
    'Richmond': (350, 50),
    'El Cerrito del Norte': (350, 85),
    'El Cerrito Plaza': (350, 120),
    'North Berkeley': (350, 155),
    'Downtown Berkeley': (350, 190),
    'Ashby': (350, 225),

    # Oakland Trunk & Interchange Hub
    'MacArthur': (375, 260),
    '19th St Oakland': (375, 295),
    '12th St Oakland': (375, 330),

    # East Bay Core & Blue/Green/Orange Split
    'Lake Merritt': (425, 365),
    'Fruitvale': (460, 395),
    'Coliseum': (495, 425),
    'San Leandro': (530, 455),
    'Bay Fair': (565, 485),

    # Blue Line East Branch (Dublin/Pleasanton)
    'Castro Valley': (665, 485),
    'West Dublin/Pleasanton': (750, 485),
    'Dublin/Pleasanton': (835, 485),

    # Orange & Green South Branch (Fremont / Berryessa)
    'Hayward': (595, 520),
    'South Hayward': (625, 550),
    'Union City': (655, 580),
    'Fremont': (680, 605),
    'Warm Springs': (705, 630),
    'Milpitas': (725, 655),
    'Berryessa/North San Jose': (745, 680),

    # San Francisco Trunk (Transbay Tube -> Daly City)
    'Embarcadero': (255, 345),
    'Montgomery St': (235, 365),
    'Powell St': (215, 385),
    'Civic Center': (195, 405),
    '16th St Mission': (175, 435),
    '24th St Mission': (175, 465),
    'Glen Park': (160, 495),
    'Balboa Park': (145, 525),
    'Daly City': (130, 555),

    # Peninsula Branch (Red & Yellow -> Millbrae)
    'Colma': (130, 585),
    'South San Francisco': (130, 615),
    'San Bruno': (130, 645),
    'Millbrae': (130, 680),
}

# The 5 Mainline BART Routes
lines = {
    'Red': [
        'Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley',
        'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland',
        'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission',
        '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma',
        'South San Francisco', 'San Bruno', 'Millbrae'
    ],
    'Yellow': [
        'Antioch', 'Pittsburg Center', 'Pittsburg/Bay Point', 'North Concord', 'Concord',
        'Pleasant Hill', 'Walnut Creek', 'Lafayette', 'Orinda', 'Rockridge',
        'MacArthur', '19th St Oakland', '12th St Oakland', 'Embarcadero',
        'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission',
        '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma',
        'South San Francisco', 'San Bruno', 'Millbrae'
    ],
    'Orange': [
        'Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley',
        'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland',
        'Lake Merritt', 'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair',
        'Hayward', 'South Hayward', 'Union City', 'Fremont', 'Warm Springs',
        'Milpitas', 'Berryessa/North San Jose'
    ],
    'Green': [
        'Daly City', 'Balboa Park', 'Glen Park', '24th St Mission', '16th St Mission',
        'Civic Center', 'Powell St', 'Montgomery St', 'Embarcadero', 'Lake Merritt',
        'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair', 'Hayward',
        'South Hayward', 'Union City', 'Fremont', 'Warm Springs', 'Milpitas',
        'Berryessa/North San Jose'
    ],
    'Blue': [
        'Daly City', 'Balboa Park', 'Glen Park', '24th St Mission', '16th St Mission',
        'Civic Center', 'Powell St', 'Montgomery St', 'Embarcadero', 'Lake Merritt',
        'Fruitvale', 'Coliseum', 'San Leandro', 'Bay Fair', 'Castro Valley',
        'West Dublin/Pleasanton', 'Dublin/Pleasanton'
    ]
}

line_colors = {
    'Red': BART_RED,
    'Yellow': BART_YELLOW,
    'Orange': BART_ORANGE,
    'Green': BART_GREEN,
    'Blue': BART_BLUE
}

# Build connected graph for shortest-path calculation
graph = {stn: [] for stn in stations}
for stn_list in lines.values():
    for i in range(len(stn_list) - 1):
        a, b = stn_list[i], stn_list[i + 1]
        if b not in graph[a]:
            graph[a].append(b)
        if a not in graph[b]:
            graph[b].append(a)


def find_path(start, stop):
    if start == stop:
        return [start]
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == stop:
            return path
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])
    return []


def draw_parallel_tracks():
    segments = {}
    for line_name, stn_list in lines.items():
        for i in range(len(stn_list) - 1):
            s1, s2 = stn_list[i], stn_list[i + 1]
            pair = (s1, s2) if s1 < s2 else (s2, s1)
            segments.setdefault(pair, [])
            if line_name not in segments[pair]:
                segments[pair].append(line_name)

    order = ['Red', 'Yellow', 'Orange', 'Green', 'Blue']

    for (s1, s2), active_lines in segments.items():
        active_lines.sort(key=lambda x: order.index(x))
        x1, y1 = stations[s1]
        x2, y2 = stations[s2]

        dx = x2 - x1
        dy = y2 - y1
        length = (dx ** 2 + dy ** 2) ** 0.5
        if length == 0:
            continue

        px = -dy / length
        py = dx / length
        spacing = 3.5
        n = len(active_lines)

        is_transbay = {s1, s2} in ({'12th St Oakland', 'Embarcadero'}, {
                                   'Lake Merritt', 'Embarcadero'})

        for idx, l_name in enumerate(active_lines):
            shift = (idx - (n - 1) / 2.0) * spacing
            ox, oy = px * shift, py * shift
            c.create_line(
                x1 + ox, y1 + oy, x2 + ox, y2 + oy,
                fill=line_colors[l_name],
                width=3.0,
                dash=(6, 3) if is_transbay else None,
                capstyle=tk.ROUND
            )


def draw_route(path):
    c.delete('route')
    if len(path) < 2:
        return

    coords = []
    for stn in path:
        x, y = stations[stn]
        coords.extend([x - 8, y - 8])

    c.create_line(
        *coords,
        fill='#00E676',
        width=4.5,
        capstyle=tk.ROUND,
        joinstyle=tk.ROUND,
        tags='route'
    )

    first_station = path[0]
    last_station = path[-1]
    sx, sy = stations[first_station]
    ex, ey = stations[last_station]
    c.create_oval(sx - 8, sy - 8, sx + 8, sy + 8,
                  outline='#00C853', width=3, tags='route')
    c.create_oval(ex - 8, ey - 8, ex + 8, ey + 8,
                  outline='#D50000', width=3, tags='route')


def calculate():
    start = start_station.get()
    stop = stop_station.get()

    if not start or not stop:
        farelabel.configure(
            text='Select Start & Stop stations (or click dots on the map)')
        return

    path = find_path(start, stop)
    n_stops = max(0, len(path) - 1)

    if n_stops == 0:
        fare = 0.00
    else:
        sf_side = {
            'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center',
            '16th St Mission', '24th St Mission', 'Glen Park', 'Balboa Park',
            'Daly City', 'Colma', 'South San Francisco', 'San Bruno', 'Millbrae'
        }
        crossed_bay = (start in sf_side) != (stop in sf_side)
        fare = 2.30 + (n_stops * 0.55)
        if crossed_bay:
            fare += 1.50

    farelabel.configure(
        text=f'{start}  ->  {stop}   |   BART FARE: ${fare:.2f} ({n_stops} stops)')
    draw_route(path)


def on_station_click(stn_name):
    if not start_station.get() or (start_station.get() and stop_station.get()):
        start_station.set(stn_name)
        stop_station.set('')
        c.delete('route')
        sx, sy = stations[stn_name]
        c.create_oval(sx - 8, sy - 8, sx + 8, sy + 8,
                      outline='#00C853', width=3, tags='route')
        farelabel.configure(
            text=f'Start: {stn_name} - Now click or choose your Stop station')
    else:
        stop_station.set(stn_name)
        calculate()


window = tk.Tk()
window.title("San Francisco Bay Area BART System Map (5 Lines & 48 Stations)")
window.configure(bg=BART_NAVY)
window.geometry("950x800+10+0")

c = tk.Canvas(window, width=920, height=700, bg=LAND_BG, highlightthickness=0)
c.pack(pady=8)

# 1. San Francisco Bay Water
c.create_polygon(
    245, 160, 330, 160, 355, 340, 660, 695,
    200, 695, 225, 420, 260, 330,
    fill=BAY_WATER, outline='#B2E2F2', width=2
)
c.create_text(335, 500, text='SAN FRANCISCO\nBAY',
              fill='#7BBED6', font=('Helvetica', 11, 'bold italic'))

# 2. Draw all 5 parallel BART lanes
draw_parallel_tracks()

# 3. Draw Station Markers & Positioned Labels
interchanges = {
    'MacArthur', '19th St Oakland', '12th St Oakland', 'Embarcadero',
    'Lake Merritt', 'Coliseum', 'Bay Fair', 'Daly City', 'San Bruno'
}

left_labels = {
    'Richmond', 'El Cerrito del Norte', 'El Cerrito Plaza', 'North Berkeley',
    'Downtown Berkeley', 'Ashby', 'MacArthur', '19th St Oakland', '12th St Oakland',
    'Embarcadero', 'Montgomery St', 'Powell St', 'Civic Center', '16th St Mission',
    '24th St Mission', 'Glen Park', 'Balboa Park', 'Daly City', 'Colma',
    'South San Francisco', 'San Bruno', 'Millbrae'
}
top_labels = {
    'Antioch', 'Pittsburg/Bay Point', 'North Concord',
    'Concord', 'Pleasant Hill', 'Walnut Creek', 'Lafayette', 'Orinda',
    'Rockridge', 'Castro Valley', 'Dublin/Pleasanton'
}
bottom_labels = {
    'Pittsburg Center', 'West Dublin/Pleasanton'
}


for stn, (x, y) in stations.items():
    tag_name = f"stn_{stn}"

    # Large invisible hitbox so stations (including Berryessa) are easy to click
    c.create_oval(x - 14, y - 14, x + 14, y + 14,
                  fill='', outline='', tags=tag_name)

    if stn in interchanges:
        c.create_oval(x - 6, y - 6, x + 6, y + 6, fill='white',
                      outline='black', width=2, tags=tag_name)
    else:
        c.create_oval(x - 4.5, y - 4.5, x + 4.5, y + 4.5,
                      fill='white', outline='#1F2937', width=1.8, tags=tag_name)

    if stn in left_labels:
        c.create_text(x - 9, y, text=stn, anchor='e', fill='#111827',
                      font=('Helvetica', 7, 'bold'), tags=tag_name)
    elif stn in top_labels:
        c.create_text(x, y - 10, text=stn, anchor='s', fill='#111827',
                      font=('Helvetica', 7, 'bold'), tags=tag_name)
    elif stn in bottom_labels:
        c.create_text(x, y + 10, text=stn, anchor='n', fill='#111827',
                      font=('Helvetica', 7, 'bold'), tags=tag_name)
    else:
        label_text = 'Union City (I live here)' if stn == 'Union City' else stn
        label_color = '#00539B' if stn == 'Union City' else '#111827'
        c.create_text(x + 9, y, text=label_text, anchor='w',
                      fill=label_color, font=('Helvetica', 7, 'bold'), tags=tag_name)

    c.tag_bind(tag_name, '<Button-1>', lambda e, s=stn: on_station_click(s))

# 4. Legend Box (Top Left)
c.create_rectangle(12, 12, 235, 165, fill='white',
                   outline='#CBD5E1', width=1.5)
c.create_text(22, 25, text='BART 5-LINE SYSTEM MAP', anchor='w',
              font=('Helvetica', 8, 'bold'), fill=BART_NAVY)

legend_items = [
    ('Red Line (Richmond - Millbrae)', BART_RED),
    ('Yellow Line (Antioch - SFO/Millbrae)', BART_YELLOW),
    ('Orange Line (Richmond - Berryessa)', BART_ORANGE),
    ('Green Line (Daly City - Berryessa)', BART_GREEN),
    ('Blue Line (Daly City - Dublin)', BART_BLUE),
    ('Selected Trip Route', '#00E676'),
]

for idx, (label_text, clr) in enumerate(legend_items):
    ly = 43 + idx * 18
    c.create_line(22, ly, 48, ly, fill=clr, width=4)
    c.create_text(55, ly, text=label_text, anchor='w',
                  font=('Helvetica', 7, 'bold'), fill='#1F2937')

# 5. Bottom Control Bar
controls = tk.Frame(window, bg=BART_NAVY)
controls.pack(pady=2)

all_stations = sorted(stations.keys())

tk.Label(controls, text='Start:', font=('Helvetica', 9, 'bold'),
         bg=BART_NAVY, fg='white').grid(row=0, column=0, padx=4)
start_station = tk.StringVar()
drop_start = tk.OptionMenu(controls, start_station, *all_stations)
drop_start.config(width=20)
drop_start.grid(row=0, column=1, padx=4)

tk.Label(controls, text='Stop:', font=('Helvetica', 9, 'bold'),
         bg=BART_NAVY, fg='white').grid(row=0, column=2, padx=4)
stop_station = tk.StringVar()
drop_stop = tk.OptionMenu(controls, stop_station, *all_stations)
drop_stop.config(width=20)
drop_stop.grid(row=0, column=3, padx=4)

btn_calc = tk.Label(
    controls, text='Calculate Fare', font=('Helvetica', 9, 'bold'),
    bg=BART_ORANGE, fg='white', padx=12, pady=4, cursor='hand2', relief='raised', bd=2
)
btn_calc.grid(row=0, column=4, padx=8)
btn_calc.bind('<Button-1>', lambda e: calculate())


farelabel = tk.Label(window, text='Click any two stations on the map (or use the menus) to calculate fare', font=(
    'Helvetica', 11, 'bold'), bg=BART_NAVY, fg='white')
farelabel.pack(pady=4)

tk.mainloop()
