'''
    Program Name: Lab16_jackcrawford_1
    Author Name: Jack Crawford
    Purpose: Getting pages from the Hacker News API and displaying it in terminal.
    Date: 8/10/25
'''

# Importing Modules
import requests
import json
from operator import itemgetter


class HackerNewsArticles:
    """Hacker News Class"""

    def __init__(self):
        """Initializes class and gets the top stories."""
        self.url="https://hacker-news.firebaseio.com/v0/topstories.json"
        self.response = requests.get(self.url)
        print(f'Status Code: {self.response.status_code}')
        self.submission_ids = self.response.json()
        self.submission_dicts = []

    def GetPages(self):
        """Gets the hacker news pages using the ids found on initalization"""
        for submission_id in self.submission_ids[:45]:
            custom_url=f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
            custom_response = requests.get(custom_url)
            print(f"id: {submission_id}\tStatus: {custom_response.status_code}")
            response_dict = custom_response.json()
 
            # Calls Add Page
            self.AddPage(submission_id, response_dict)

        self.submission_dicts = sorted(self.submission_dicts, key=itemgetter('comments'), reverse=True)


    def AddPage(self, submission_id, response_dict):
        """ Formats and adds a page to submission_dicts using passed variables"""
        try:
            submission_dict = {
                'title': response_dict['title'],
                'url': response_dict['url'],
                'hn_link': f'https://news.ycombinator.com/item?id={submission_id}',
                'comments': response_dict['descendants']
            }
        except KeyError as e:
            print("Key Error!")
        else:
            self.submission_dicts.append(submission_dict)

    def PrintPages(self):
        """ Prints found pages onto the terminal with title, discussion link, article link, and total comments"""
        for submission_dict in self.submission_dicts:
            print(f"\nTitle: {submission_dict['title']}")
            print(f"Discussion Link: {submission_dict['hn_link']}")
            print(f'Article Link: {submission_dict['url']}')
            print(f'Comments: {submission_dict['comments']}')

# Main Class
def main():
    HNA = HackerNewsArticles()
    HNA.GetPages()
    HNA.PrintPages()

# Run Main
main()