from flask import Flask, render_template, request

app = Flask(__name__)

# База данных поездов
trains_data = [
    {"from": "ТАШКЕНТ", "to": "САМАРКАНД", "time": "07:30", "arrival": "09:43", "duration": "2:13", "name": "Afrosiyob 766", "price": "311 000", "seats": 11, "class": "Эконом"},
    {"from": "ТАШКЕНТ", "to": "САМАРКАНД", "time": "14:00", "arrival": "16:13", "duration": "2:13", "name": "Afrosiyob 768", "price": "311 000", "seats": 45, "class": "Эконом"},
    {"from": "ТАШКЕНТ", "to": "САМАРКАНД", "time": "18:30", "arrival": "20:43", "duration": "2:13", "name": "Afrosiyob 770", "price": "340 000", "seats": 20, "class": "Бизнес"},
    {"from": "ТАШКЕНТ", "to": "БУХАРА", "time": "08:37", "arrival": "11:46", "duration": "3:09", "name": "Sharq 710", "price": "200 000", "seats": 205, "class": "Сидячий"},
    {"from": "ТАШКЕНТ", "to": "БУХАРА", "time": "15:20", "arrival": "18:29", "duration": "3:09", "name": "Sharq 712", "price": "210 000", "seats": 80, "class": "Купе"},
    {"from": "САМАРКАНД", "to": "ТАШКЕНТ", "time": "06:00", "arrival": "08:13", "duration": "2:13", "name": "Afrosiyob 765", "price": "311 000", "seats": 33, "class": "Эконом"},
    {"from": "САМАРКАНД", "to": "БУХАРА", "time": "10:00", "arrival": "11:30", "duration": "1:30", "name": "Sharq 711", "price": "120 000", "seats": 150, "class": "Сидячий"},
    {"from": "БУХАРА", "to": "ТАШКЕНТ", "time": "07:00", "arrival": "10:09", "duration": "3:09", "name": "Sharq 709", "price": "200 000", "seats": 90, "class": "Купе"},
    {"from": "ТАШКЕНТ", "to": "АНДИЖАН", "time": "09:00", "arrival": "12:30", "duration": "3:30", "name": "Sharq 720", "price": "180 000", "seats": 60, "class": "Сидячий"},
    {"from": "ТАШКЕНТ", "to": "НАВОИ", "time": "11:00", "arrival": "13:40", "duration": "2:40", "name": "Afrosiyob 780", "price": "260 000", "seats": 25, "class": "Эконом"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    departure = request.args.get('from', '')
    destination = request.args.get('to', '')
    date = request.args.get('date', '')

    results = [t for t in trains_data if t['from'] == departure.upper() and t['to'] == destination.upper()]

    return render_template('results.html', trains=results, city_from=departure, city_to=destination, date=date)

@app.route('/schedule')
def schedule():
    return render_template('schedule.html', trains=trains_data)

if __name__ == '__main__':
    app.run(debug=True)
