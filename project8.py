import tkinter as tk
import math

# setup main window
window = tk.Tk()
window.title("Calculator")
window.geometry("360x360")
window.resizable(0, 0)

# strip trailing zero from whole numbers


def clean_num(val):
    if isinstance(val, float) and val.is_integer():
        return str(int(val))
    return str(val)

# switch ac and ce button text


def update_ac_label():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')
    ac_btn.configure(text=' CE ' if (
        box and box != 'ERROR !!!' and '=' not in expr) else ' AC ')

# handle number and decimal clicks


def press_num(num):
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if '=' in expr or box == 'ERROR !!!':
        expr_label.configure(text='')
        box = ''

    if box.endswith(')'):
        expr_label.configure(text=expr + box + '×')
        box = ''

    if num == '.' and '.' in box:
        return

    if num == '.' and (box == '' or box.endswith(('(', '√'))):
        entr_label.configure(text=box + '0.')
        update_ac_label()
        return

    if num == 0 and box == '0':
        return

    if box == '0' and num != '.':
        entr_label.configure(text=str(num))
        update_ac_label()
        return

    entr_label.configure(text=box + str(num))
    update_ac_label()

# add open or close parenthases


def press_paren(p):
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if '=' in expr or box == 'ERROR !!!':
        expr_label.configure(text='')
        box = ''

    if p == '(':
        sep = '×(' if (box and box[-1] in '0123456789.)') else '('
        expr_label.configure(text=expr + box + sep)
        entr_label.configure(text='')
    else:
        full = expr + box
        if full.count('(') > full.count(')') and (box or full.endswith(')')):
            expr_label.configure(text=full + ')')
            entr_label.configure(text='')

    update_ac_label()

# handle math operators


def press_op(operator):
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if box == 'ERROR !!!':
        expr_label.configure(text='')
        entr_label.configure(text='')
        update_ac_label()
        return

    if '=' in expr:
        expr_label.configure(text=box + operator)
        entr_label.configure(text='')
        update_ac_label()
        return

    if not box:
        if expr.endswith(')'):
            expr_label.configure(text=expr + operator)
        elif expr and expr[-1] in '+-×÷^':
            expr_label.configure(text=expr[:-1] + operator)
        update_ac_label()
        return

    if box.endswith(('E', 'E+', 'E-', '√')):
        return

    expr_label.configure(text=expr + box + operator)
    entr_label.configure(text='')
    update_ac_label()

# scientfic notation exponent


def press_exp():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if '=' in expr or box == 'ERROR !!!':
        expr_label.configure(text='')
        box = ''

    if not box or 'E' in box or box.endswith(('(', '√', '.')):
        return

    entr_label.configure(text=box + 'E')
    update_ac_label()

# square root calculaton


def press_sqrt():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if '=' in expr or box == 'ERROR !!!':
        expr_label.configure(text='')
        box = ''

    if box == '':
        entr_label.configure(text='√(')
        update_ac_label()
        return

    if box.endswith(('(', '√', 'E', '.')):
        return

    try:
        val = float(box)
        entr_label.configure(text='ERROR !!!' if val <
                             0 else clean_num(math.sqrt(val)))
    except:
        expr_label.configure(text=expr + box + '×√(')
        entr_label.configure(text='')

    update_ac_label()

# factoral math


def press_fact():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if not box or box == 'ERROR !!!':
        return

    if '=' in expr:
        expr_label.configure(text='')

    try:
        val = float(box)
        if val < 0 or not val.is_integer() or val > 170:
            entr_label.configure(text='ERROR !!!')
        else:
            entr_label.configure(text=str(math.factorial(int(val))))
    except:
        entr_label.configure(text='ERROR !!!')

    update_ac_label()

# convert to percentage


def press_pct():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if not box or box == 'ERROR !!!':
        return

    if '=' in expr:
        expr_label.configure(text='')

    try:
        entr_label.configure(text=clean_num(float(box) / 100))
    except:
        entr_label.configure(text='ERROR !!!')

    update_ac_label()

# clear entry or reset everything


def press_ac_ce():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if box and box != 'ERROR !!!' and '=' not in expr:
        entr_label.configure(text=box[:-1])
    else:
        expr_label.configure(text='')
        entr_label.configure(text='')

    update_ac_label()

# evaluate final expresson


def press_eq():
    box = entr_label.cget('text')
    expr = expr_label.cget('text')

    if '=' in expr or box == 'ERROR !!!':
        return

    raw = expr + box
    if not raw:
        return

    diff = raw.count('(') - raw.count(')')
    if diff > 0:
        raw += ')' * diff

    expr_label.configure(text=raw + ' = ')
    py_expr = raw.replace('×', '*').replace('÷',
                                            '/').replace('^', '**').replace('√(', 'math.sqrt(')

    try:
        result = eval(py_expr, {"__builtins__": None, "math": math})
        entr_label.configure(text=clean_num(result))
    except:
        entr_label.configure(text='ERROR !!!')

    update_ac_label()


# top and bottom diplay labels
expr_label = tk.Label(window, text='', bg='grey', height=3,
                      borderwidth=3, relief='ridge', anchor=tk.E)
expr_label.grid(column=0, row=0, columnspan=5, sticky=tk.NSEW)

entr_label = tk.Label(window, text='', bg='grey', font=(
    'Arial bold', 15), height=3, borderwidth=3, relief='ridge', anchor=tk.E)
entr_label.grid(column=0, row=1, columnspan=5, sticky=tk.NSEW)

# layout all calulator buttons
buttons = [
    (' x! ', 2, 0, 1, press_fact),
    (' ( ',  2, 1, 1, lambda: press_paren('(')),
    (' ) ',  2, 2, 1, lambda: press_paren(')')),
    (' % ',  2, 3, 1, press_pct),
    (' AC ', 2, 4, 1, press_ac_ce),
    (' √ ',  3, 0, 1, press_sqrt),
    (' 7 ',  3, 1, 1, lambda: press_num(7)),
    (' 8 ',  3, 2, 1, lambda: press_num(8)),
    (' 9 ',  3, 3, 1, lambda: press_num(9)),
    (' ÷ ',  3, 4, 1, lambda: press_op('÷')),
    (' xʸ ', 4, 0, 1, lambda: press_op('^')),
    (' 4 ',  4, 1, 1, lambda: press_num(4)),
    (' 5 ',  4, 2, 1, lambda: press_num(5)),
    (' 6 ',  4, 3, 1, lambda: press_num(6)),
    (' × ',  4, 4, 1, lambda: press_op('×')),
    (' EXP ', 5, 0, 1, press_exp),
    (' 1 ',  5, 1, 1, lambda: press_num(1)),
    (' 2 ',  5, 2, 1, lambda: press_num(2)),
    (' 3 ',  5, 3, 1, lambda: press_num(3)),
    (' - ',  5, 4, 1, lambda: press_op('-')),
    (' . ',  6, 0, 1, lambda: press_num('.')),
    (' 0 ',  6, 1, 1, lambda: press_num(0)),
    (' = ',  6, 2, 2, press_eq),
    (' + ',  6, 4, 1, lambda: press_op('+')),
]

for (txt, r, c, span, cmd) in buttons:
    btn = tk.Button(text=txt, font=('Arial', 12),
                    fg='black', bg='grey', command=cmd)
    btn.grid(row=r, column=c, columnspan=span, sticky=tk.NSEW)
    if txt == ' AC ':
        ac_btn = btn

# make grid rows and columns stretch
for i in range(7):
    window.grid_rowconfigure(i, weight=1)
for i in range(5):
    window.grid_columnconfigure(i, weight=1)

tk.mainloop()
