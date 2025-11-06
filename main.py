from flask import Flask
from scraper.bestjobs_scraper import BestJobsScraper

app = Flask(__name__)

@app.route('/scrape_bestjobs')
def scrape():
    scraper = BestJobsScraper()
    scraper.start_scraping()

@app.route('/scrape_bestjobs/<int:iterations>')
def scrape_iterations(iterations):
    scraper = BestJobsScraper()
    scraper.scrape_items(iterations)
    return f"Scraped {iterations} iterations from BestJobs."

@app.route('/get_data')
def get_data():
    scraper = BestJobsScraper()
    data = scraper.get_data_from_json()
    return data

if __name__ == '__main__':
    app.run(debug=True)