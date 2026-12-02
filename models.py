# Entity business model
# Used to save application state
# __ => dunder => double underscore
# contains all newsletters
import random
import re

import requests


class Newsletters:
    
    def __init__(self):
        self.__newsletters = []
        
    def add(self, newsletter : Newsletter) -> str:
        self.__newsletters.append(newsletter)
    
    def delete_all(self):
        self.__newsletters.clear()
    
    def get_all(self):
        return self.__newsletters
        
    def delete(self, newsletter_id):
        newsletter_to_remove = self.filter_by_id(newsletter_id)
        self.__newsletters.remove(newsletter_to_remove)
        
    def filter_by_id(self, newsletter_id):
        return next(filter(lambda newsletter : newsletter.id == newsletter_id, self.__newsletters), None)
    
    def filter_by_title(self, title):
        result = []
        for newsletter in self.__newsletters:
            if re.search(title, newsletter["newsletter_title"]):
                result.append(newsletter)
        return result        
        
    def to_json(self):
        return {
            "newsletters": [newsletter.to_json() for newsletter in self.__newsletters]
        }
        
    def next_id(self):
        return len(self.__newsletters)

# contains all news of one newsletter
class Newsletter:
    
    def __init__(self, id, title):
        self.__id = id
        self.__title = title
        self.__news = []
    
    @property
    def id(self):
        return self.__id
    
    @property
    def news(self):
        return self.__news
    
    def write_news(self, news : News):
        self.__news.append(news)
        
    def to_json(self):
        return {
            "newsletter_title": self.__title,
            "newsletter_id": self.__id,
            "news": [news.to_json() for news in self.__news]
        }
        
    def to_json_simple(self):
        return {
            "newsletter_title": self.__title,
            "newsletter_id": self.__id,
            "news": None
        }
    
    def next_id(self):
        return len(self.__news)

    def __eq__(self, other):
        return self.__id == other.__id and self.__title == other.__title

# only one news    
class News:
    
    def __init__(self, id, title, content = None):
        self.__id = id
        self.__title = title
        self.__content = content
    
    def to_json(self):
        return {
            "news_id": self.__id,
            "news_title": self.__title,
            "news_content": self.__content
        }

    def set_default_content(self):
        post_number = random.randint(0, 100)
        response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_number}')
        response_json = response.json()
        self.__content = response_json["body"]
   
# DTO
# Include resources to transfer to client
class DTONewsletter:
    ...
    
class DTONews:
    ...