from flask import Flask, render_template
from inflation_data import get_inflation_stats
from inflation_news import get_latest_news

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/news')
def news():
    news_articles = get_latest_news()
    return render_template('news.html', articles=news_articles)

@app.route('/stats')
def stats():
    inflation_stats = get_inflation_stats()
    return render_template('stats.html', stats=inflation_stats)

if __name__ == '__main__':
    app.run(debug=True)
