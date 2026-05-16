import sqlite3 as s3
import os
import time as tm
import hashlib as h
import binascii as b
import threading as th
import webbrowser as w
from datetime import datetime
from functools import wraps as wr
from flask import Flask
from flask import request as rq
from flask import session as ss
from flask import redirect as rd
from flask import render_template_string as rts

qwe = Flask(__name__)
qwe.secret_key = "my_super_secret_key_123"

asd = "app.db"

zxc = """
body { 
    background-color: #F0F0F0; 
    color: #000000; 
    font-family: 'Segoe UI', Tahoma, Arial, sans-serif; 
    font-size: 9pt; 
    margin: 0; 
    padding: 20px; 
}
.box { 
    background-color: #F0F0F0; 
    max-width: 500px; 
    margin: 0 auto; 
}
.head { 
    margin-bottom: 20px; 
    border-bottom: 1px solid #A0A0A0; 
    padding-bottom: 10px; 
}
.head a { 
    text-decoration: none; 
    color: #000; 
    background-color: #E1E1E1; 
    border: 1px solid #ADADAD; 
    padding: 4px 12px; 
    margin-right: 5px; 
    font-size: 9pt; 
    display: inline-block; 
}
.head a:hover { 
    background-color: #E5F1FB; 
    border-color: #0078D7; 
}
.btn { 
    background-color: #E1E1E1; 
    color: #000; 
    border: 1px solid #ADADAD; 
    padding: 5px 15px; 
    cursor: pointer; 
    font-size: 9pt; 
    min-width: 100px; 
    display: inline-block; 
    text-decoration: none; 
    text-align: center; 
    margin-top: 10px; 
}
.btn:hover { 
    background-color: #E5F1FB; 
    border-color: #0078D7; 
}
.inp { 
    width: 100%; 
    padding: 4px; 
    margin-bottom: 10px; 
    background-color: #FFFFFF; 
    border: 1px solid #7A7A7A; 
    font-size: 9pt; 
    box-sizing: border-box; 
}
table { 
    width: 100%; 
    border-collapse: collapse; 
    margin-top: 15px; 
    background-color: #FFFFFF; 
    border: 1px solid #A0A0A0; 
}
th, td { 
    padding: 5px; 
    text-align: left; 
    border: 1px solid #E0E0E0; 
    font-size: 9pt; 
}
th { 
    background-color: #F0F0F0; 
    border-bottom: 1px solid #A0A0A0; 
    font-weight: normal; 
}
.err { 
    color: #FF0000; 
    margin-bottom: 10px; 
    font-size: 9pt; 
}
.q-box { 
    border: 1px solid #D0D0D0; 
    padding: 10px; 
    margin-bottom: 10px; 
    background-color: #FFFFFF; 
}
.lbl { 
    display: block; 
    padding: 3px 0; 
    cursor: pointer; 
    font-size: 9pt; 
}
h2 { 
    font-size: 11pt; 
    font-weight: bold; 
    margin: 0 0 15px 0; 
}
label { 
    font-size: 9pt; 
}
"""

rty = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Система тестирования</title>
    <style>{{ css|safe }}</style>
</head>
<body>
    <div class="box">
        <div class="head">
            <span style="font-weight:bold; margin-right:15px; font-size:10pt;">Система тестирования</span>
            {% if u %}
                <span style="float: right;">Пользователь: <b>{{ u }}</b></span>
            {% endif %}
            <br><br>
            <a href="/">Главное окно</a>
            {% if u %}
                <a href="/stat">Таблица лидеров</a>
                <a href="/out">Выйти из системы</a>
            {% else %}
                <a href="/log">Авторизация</a>
                <a href="/reg">Регистрация</a>
            {% endif %}
        </div>
        {% if err %}
            <div class="err">Ошибка: {{ err }}</div>
        {% endif %}
        {{ html|safe }}
    </div>
</body>
</html>
"""

fgh = {
    "легко": [
        {"id": "e1", "type": "radio", "q": "Что выведет команда print(type([]))?",
         "a": ["&lt;class 'list'&gt;", "&lt;class 'dict'&gt;", "&lt;class 'tuple'&gt;"], "r": 0},
        {"id": "e2", "type": "radio", "q": "Какой оператор используется для возведения в степень?",
         "a": ["^", "**", "//"], "r": 1},
        {"id": "e3", "type": "text", "q": "Напишите встроенную функцию Python для определения длины списка:",
         "r": "len"},
        {"id": "e4", "type": "radio", "q": "Как правильно создать пустой словарь?", "a": ["{}", "[]", "()"], "r": 0},
        {"id": "e5", "type": "text", "q": "Какое ключевое слово используется для объявления функции?", "r": "def"},
        {"id": "e6", "type": "radio", "q": "Каким символом начинаются комментарии в Python?", "a": ["//", "/*", "#"],
         "r": 2},
        {"id": "e7", "type": "text", "q": "Напишите логическое значение ИСТИНА в Python (с учетом регистра):",
         "r": "True"},
        {"id": "e8", "type": "radio", "q": "Что делает функция input()?",
         "a": ["Выводит текст", "Считывает ввод пользователя", "Удаляет файл"], "r": 1},
        {"id": "e9", "type": "text", "q": "Напишите оператор проверки на равенство двух переменных:", "r": "=="},
        {"id": "e10", "type": "radio", "q": "Какой из этих типов данных изменяемый?", "a": ["tuple", "int", "list"],
         "r": 2}
    ],
    "средне": [
        {"id": "m1", "type": "radio", "q": "Что вернет выражение bool('False')?", "a": ["True", "False", "None"],
         "r": 0},
        {"id": "m2", "type": "text", "q": "Напишите метод строк, который удаляет пробелы по краям:", "r": "strip"},
        {"id": "m3", "type": "radio", "q": "Для чего используется оператор yield?",
         "a": ["Для возврата значения", "Для создания генераторов", "Для обработки ошибок"], "r": 1},
        {"id": "m4", "type": "text", "q": "Как называется магический метод инициализации класса (конструктор)?",
         "r": "__init__"},
        {"id": "m5", "type": "radio", "q": "Что делает ключевое слово continue?",
         "a": ["Выходит из цикла", "Переходит к следующей итерации цикла", "Завершает программу"], "r": 1},
        {"id": "m6", "type": "text", "q": "Какой метод добавляет элемент в конец списка?", "r": "append"},
        {"id": "m7", "type": "radio", "q": "Можно ли в качестве ключа словаря использовать список?",
         "a": ["Да", "Нет, список неизменяем", "Нет, список изменяем"], "r": 2},
        {"id": "m8", "type": "text", "q": "Какое ключевое слово используется для перехвата исключений?", "r": "except"},
        {"id": "m9", "type": "radio", "q": "Что такое *args в определении функции?",
         "a": ["Именованные аргументы", "Указатель на функцию", "Произвольное число позиционных аргументов"], "r": 2},
        {"id": "m10", "type": "text", "q": "Напишите название модуля для работы с регулярными выражениями:", "r": "re"}
    ],
    "сложно": [
        {"id": "h1", "type": "radio", "q": "Что такое GIL в CPython?",
         "a": ["Блокировка потоков интерпретатора", "Аппаратный ускоритель", "Сборщик мусора"], "r": 0},
        {"id": "h2", "type": "text",
         "q": "Напишите название встроенной функции, объединяющей элементы нескольких итерируемых объектов в кортежи:",
         "r": "zip"},
        {"id": "h3", "type": "radio", "q": "Какой алгоритм сортировки используется в Python (Timsort)?",
         "a": ["Слияние и Вставка", "Быстрая сортировка", "Пузырек"], "r": 0},
        {"id": "h4", "type": "text", "q": "Какой декоратор делает метод класса статическим?", "r": "@staticmethod"},
        {"id": "h5", "type": "radio", "q": "Что такое метаклассы?",
         "a": ["Классы, создающие другие классы", "Абстрактные структуры данных", "Модули Си"], "r": 0},
        {"id": "h6", "type": "text", "q": "Ключевое слово для создания анонимной функции:", "r": "lambda"},
        {"id": "h7", "type": "radio", "q": "Какой метод вызывается сборщиком мусора перед уничтожением объекта?",
         "a": ["__del__", "__remove__", "__destroy__"], "r": 0},
        {"id": "h8", "type": "text",
         "q": "Как называется структура данных, которая используется под капотом у словарей (dict)? (два слова слитно)",
         "r": "hashtable"},
        {"id": "h9", "type": "radio", "q": "В чем разница между is и == ?",
         "a": ["is проверяет тип, == проверяет значение",
               "is проверяет идентичность объектов в памяти, == проверяет равенство значений", "Разницы нет"], "r": 1},
        {"id": "h10", "type": "text",
         "q": "Какая библиотека считается стандартом для научных вычислений и работы с матрицами в Python?",
         "r": "numpy"}
    ]
}


def f1():
    a = s3.connect(asd)
    s = a.cursor()

    tbl1 = "CREATE TABLE IF NOT EXISTS u (id INTEGER PRIMARY KEY AUTOINCREMENT, n TEXT UNIQUE, p TEXT)"
    s.execute(tbl1)

    tbl2 = """CREATE TABLE IF NOT EXISTS test_results_final (
              id INTEGER PRIMARY KEY AUTOINCREMENT, 
              uid INTEGER, 
              lvl TEXT, 
              sec REAL, 
              score_str TEXT, 
              pts INTEGER, 
              dt DATETIME DEFAULT CURRENT_TIMESTAMP)"""
    s.execute(tbl2)

    a.commit()
    a.close()


def f2(p):
    s = os.urandom(32)
    k = h.pbkdf2_hmac('sha256', p.encode(), s, 100000)
    res = s + k
    return b.hexlify(res).decode()


def f3(p, hs):
    bh = b.unhexlify(hs)
    s = bh[:32]
    k = bh[32:]
    c = h.pbkdf2_hmac('sha256', p.encode(), s, 100000)
    return c == k


def f4(f):
    @wr(f)
    def wrapper(*a_args, **kw_args):
        if 'uid' not in ss:
            return rd('/log')
        return f(*a_args, **kw_args)

    return wrapper


def f5_calc(user_answers, level, sec):
    arr = fgh.get(level, [])
    ok = 0
    total = len(arr)

    for x in arr:
        q_id = x["id"]
        u_ans = str(user_answers.get(q_id, "")).strip().lower()

        if x["type"] == "radio":
            r_ans = str(x["r"])
            if u_ans == r_ans:
                ok += 1
        elif x["type"] == "text":
            r_ans = str(x["r"]).strip().lower()
            if u_ans == r_ans or u_ans == r_ans + "()":
                ok += 1
            elif r_ans.startswith("@") and u_ans == r_ans[1:]:
                ok += 1

    div_sec = sec if sec > 0 else 1
    pts = int((ok * 1000) / div_sec)

    return {"ok": ok, "total": total, "pts": pts}


def f6(h_str, e_str=None):
    un = ss.get('un')
    res = rts(
        rty,
        css=zxc,
        html=h_str,
        u=un,
        err=e_str
    )
    return res


@qwe.route('/')
def r1():
    if 'uid' in ss:
        name = ss['un']
        x = f"<h2>Здравствуйте, {name}!</h2>"
        x += "<form action='/start' method='POST'>"
        x += "<label>Выберите уровень сложности:</label><br>"
        x += "<select name='lvl' class='inp'>"
        x += "<option value='легко'>Легкий</option>"
        x += "<option value='средне'>Средний</option>"
        x += "<option value='сложно'>Сложный</option>"
        x += "</select>"
        x += "<button class='btn'>Начать тестирование</button>"
        x += "</form>"
    else:
        x = "<h2>Добро пожаловать</h2>"
        x += "<p>Для работы с программой необходимо войти в систему.</p>"
        x += "<a href='/log' class='btn'>Вход в систему</a>"
    return f6(x)


@qwe.route('/reg', methods=['GET', 'POST'])
def r2():
    e = None
    if rq.method == 'POST':
        n = rq.form.get('n')
        p = rq.form.get('p')
        c = s3.connect(asd)
        x = c.cursor()

        x.execute("SELECT rowid FROM u WHERE n=?", (n,))
        chk = x.fetchone()

        if chk:
            e = "Данное имя пользователя уже занято."
        else:
            x.execute("INSERT INTO u (n, p) VALUES (?, ?)", (n, f2(p)))
            c.commit()
            c.close()
            return rd('/log')

        c.close()

    h_form = "<h2>Создание учетной записи</h2>"
    h_form += "<form method='POST'>"
    h_form += "<label>Имя пользователя:</label>"
    h_form += "<input name='n' class='inp' required>"
    h_form += "<label>Пароль:</label>"
    h_form += "<input type='password' name='p' class='inp' required>"
    h_form += "<button class='btn'>Зарегистрироваться</button>"
    h_form += "</form>"

    return f6(h_form, e)


@qwe.route('/log', methods=['GET', 'POST'])
def r3():
    e = None
    if rq.method == 'POST':
        n = rq.form.get('n')
        p = rq.form.get('p')
        c = s3.connect(asd)
        x = c.cursor()

        x.execute("SELECT rowid, p FROM u WHERE n=?", (n,))
        d = x.fetchone()
        c.close()

        if d and f3(p, d[1]):
            ss['uid'] = d[0]
            ss['un'] = n
            return rd('/')

        e = "Неверное имя пользователя или пароль."

    h_form = "<h2>Авторизация</h2>"
    h_form += "<form method='POST'>"
    h_form += "<label>Имя пользователя:</label>"
    h_form += "<input name='n' class='inp' required>"
    h_form += "<label>Пароль:</label>"
    h_form += "<input type='password' name='p' class='inp' required>"
    h_form += "<button class='btn'>Войти</button>"
    h_form += "</form>"

    return f6(h_form, e)


@qwe.route('/out')
def r4():
    ss.clear()
    return rd('/')


@qwe.route('/start', methods=['POST'])
@f4
def r_start():
    ss['t_lvl'] = rq.form.get('lvl', 'легко')
    ss['t_ans'] = {}
    ss['t_start'] = tm.time()
    return rd('/test?q=0')


@qwe.route('/test')
@f4
def r5():
    if 't_lvl' not in ss:
        return rd('/')

    l = ss['t_lvl']
    arr = fgh.get(l, [])

    try:
        idx = int(rq.args.get('q', 0))
    except ValueError:
        idx = 0

    if idx >= len(arr):
        return rd('/finish')

    q = arr[idx]

    h = f"<h2>Вопрос {idx + 1} из {len(arr)} (Уровень: {l})</h2>"
    h += f"<div class='q-box'><b>Задание:</b> {q['q']}<br><br>"

    h += f"<form action='/step' method='POST' id='frm'>"
    h += f"<input type='hidden' name='idx' value='{idx}'>"
    h += f"<input type='hidden' name='qid' value='{q['id']}'>"

    if q['type'] == 'radio':
        opts = q['a']
        for j, a in enumerate(opts):
            h += f"<label class='lbl'><input type='radio' name='ans' value='{j}' required> {a}</label>"
    elif q['type'] == 'text':
        h += f"<input type='text' name='ans' class='inp' placeholder='Введите ответ...' required autocomplete='off'>"

    h += f"</div><button type='submit' class='btn'>Ответить</button></form>"

    return f6(h)


@qwe.route('/step', methods=['POST'])
@f4
def r_step():
    idx = int(rq.form.get('idx', 0))
    qid = rq.form.get('qid')
    ans = rq.form.get('ans')

    answers = ss.get('t_ans', {})
    answers[qid] = ans
    ss['t_ans'] = answers
    ss.modified = True

    next_idx = idx + 1
    return rd(f'/test?q={next_idx}')


@qwe.route('/finish')
@f4
def r6():
    if 't_lvl' not in ss:
        return rd('/')

    l = ss['t_lvl']
    answers = ss.get('t_ans', {})
    start_time = ss.get('t_start', tm.time())
    sec = tm.time() - start_time

    res = f5_calc(answers, l, sec)

    c = s3.connect(asd)
    x = c.cursor()

    u_name = ss['un']
    x.execute("SELECT rowid FROM u WHERE n=?", (u_name,))
    u_row = x.fetchone()
    u_id = u_row[0] if u_row else 0

    score_str = f"{res['ok']}/{res['total']}"
    r_pts = res['pts']

    i_str = "INSERT INTO test_results_final (uid, lvl, sec, score_str, pts) VALUES (?, ?, ?, ?, ?)"
    x.execute(i_str, (u_id, l, sec, score_str, r_pts))

    c.commit()
    c.close()

    ss.pop('t_lvl', None)
    ss.pop('t_ans', None)
    ss.pop('t_start', None)

    h = "<h2>Тест завершён!</h2>"
    h += "<div class='q-box'>"
    h += f"Сложность: <b>{l}</b><br><br>"
    h += f"Затрачено времени: <b>{sec:.1f} сек.</b><br><br>"
    h += f"Правильные ответы: <b>{score_str}</b><br><br>"
    h += f"<span style='font-size: 11pt;'>Итоговые баллы: <b>{r_pts}</b></span>"
    h += "</div>"
    h += "<a href='/stat' class='btn'>Перейти к таблице результатов</a> "
    h += "<a href='/' class='btn'>На главную</a>"

    return f6(h)


@qwe.route('/stat')
@f4
def r7():
    c = s3.connect(asd)
    x = c.cursor()

    s_str = """
    SELECT u.n, r.lvl, r.sec, r.score_str, r.pts, r.dt 
    FROM test_results_final r
    LEFT JOIN u ON r.uid = u.rowid
    ORDER BY r.id DESC
    """

    x.execute(s_str)
    d = x.fetchall()
    c.close()

    h = "<h2>Таблица результатов (Лидеры)</h2>"

    if not d:
        h += "<p>Пока нет ни одного результата.</p>"
    else:
        h += "<table>"
        h += "<tr><th>Имя</th><th>Дата и время</th><th>Сложность</th><th>Время (сек)</th><th>Результат</th><th>Баллы</th></tr>"

        for r in d:
            c_name = r[0] if r[0] else "Неизвестно"
            c_lvl = r[1]
            c_sec = r[2]
            c_score = r[3]
            c_pts = r[4]
            raw_dt = str(r[5])

            try:
                db_date = datetime.strptime(raw_dt, '%Y-%m-%d %H:%M:%S')
                c_dt = db_date.strftime('%d.%m.%Y %H:%M')
            except:
                c_dt = raw_dt

            h += f"<tr><td><b>{c_name}</b></td><td>{c_dt}</td><td>{c_lvl}</td><td>{c_sec:.1f}</td><td>{c_score}</td><td>{c_pts}</td></tr>"

        h += "</table>"
    return f6(h)


def f7():
    tm.sleep(1)
    w.open('http://127.0.0.1:8080/')


if __name__ == '__main__':
    f1()
    bg_th = th.Thread(target=f7, daemon=True)
    bg_th.start()
    qwe.run(host='127.0.0.1', port=8080, debug=False)