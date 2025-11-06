import requests
import json
import time

limit = 64
items_counter = 0
cursor = "WzM1LjA5NjMsMTc2MTY1NjQ4ODAwMF0="

# url = "https://www.bestjobs.eu/api/proxy/v2/jobs?limit=64&cursor=WzM1LjA5NjMsMTc2MTY1NjQ4ODAwMF0="

class BestJobsScraper:
    def __init__(self):
        self.base_url = "https://www.bestjobs.eu/api/proxy/v2/jobs"
        self.limit = 64
        self.cursor = "WzM1LjA5NjMsMTc2MTY1NjQ4ODAwMF0="
        self.items_counter = 0

    def start_scraping(self): 
        url = f"{self.base_url}?limit={self.limit}&cursor={self.cursor}"
        response = requests.get(url)
        data = response.json()
        items = data["items"]
        print(f"Number of jobs retrieved: {len(items)}")
        next_cursor = data["nextCursor"]
        print(f"Next cursor: {next_cursor}")
        self.items_counter += len(items)
        print(f"Total items so far: {self.items_counter}")
        while next_cursor:
            url = f"{self.base_url}?limit={self.limit}&cursor={next_cursor}"
            response = requests.get(url)
            data = response.json()
            items = data["items"]
            print(f"Number of jobs retrieved: {len(items)}")
            next_cursor = data["nextCursor"]
            print(f"Next cursor: {next_cursor}")
            self.items_counter += len(items)
            print(f"Total items so far: {self.items_counter}")
            json.dump(response.json(), open("bestjobs_jobs.json", "w"), indent=4)
            time.sleep(1)

    def scrape_items(self, iter_cnt):
        url = f"{self.base_url}?limit={self.limit}&cursor={self.cursor}"
        response = requests.get(url)
        data = response.json()
        items = data["items"]
        print(f"Number of jobs retrieved: {len(items)}")
        next_cursor = data["nextCursor"]
        print(f"Next cursor: {next_cursor}")
        self.items_counter += len(items)
        print(f"Total items so far: {self.items_counter}")
        iter_cnt -= 1
        while iter_cnt > 0:
            url = f"{self.base_url}?limit={self.limit}&cursor={next_cursor}"
            response = requests.get(url)
            data = response.json()
            items = data["items"]
            print(f"Number of jobs retrieved: {len(items)}")
            next_cursor = data["nextCursor"]
            print(f"Next cursor: {next_cursor}")
            self.items_counter += len(items)
            print(f"Total items so far: {self.items_counter}")
            json.dump(response.json(), open("bestjobs_jobs.json", "w"), indent=4)
            time.sleep(1)
            iter_cnt -= 1
    def get_data_from_json(self):
        with open("bestjobs_jobs.json", "r") as f:
            data = json.load(f)
        return data