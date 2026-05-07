from flask import Flask, render_template, request

app = Flask(__name__)

# Имитация базы данных поездов
trains_data = [
    {"from": "ТАШКЕНТ", "to": "САМАРКАНД", "time": "07:30", "arrival": "09:43", "name": "Afrosiyob 766Ф", "price": "311 000"},
    {"from": "ТАШКЕНТ", "to": "БУХАРА", "time": "08:37", "arrival": "11:46", "name": "Sharq 710Ф", "price": "200 000"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    # Получаем данные из формы поиска
    departure = request.args.get('from')
    destination = request.args.get('to')
    
    # Фильтруем наш список поездов
    results = [t for t in trains_data if t['from'] == departure.upper() and t['to'] == destination.upper()]
    
    return render_template('results.html', trains=results, city_to=destination)

if __name__ == '__main__':
    app.run(debug=True)