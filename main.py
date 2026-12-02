import random
import re
from math import ceil

import requests
from flask import Flask, request

from models import Newsletters, Newsletter

app = Flask(__name__)

newsletters = Newsletters()

def build_newsletter_json(newsletter : Newsletter):
    newsletter_json = newsletter.to_json_simple()
    newsletter_id = newsletter.id
    newsletter_json["news"] = {
                "resources": {
                    "uri": "news",
                    "url": f"/newsletters/{newsletter_id}/news",
                    "method": "GET"
                }
            }
    newsletter_json["resources"] = [
                {
                    "uri": f"{newsletter_id}",
                    "url": f"/newsletters/{newsletter_id}",
                    "method": "GET"
                },
                {
                    "uri": f"{newsletter_id}",
                    "url": f"/newsletters/{newsletter_id}",
                    "method": "DELETE"
                }
            ]
    return newsletter_json

@app.get('/')
def index():
    return {
        "resources": [
            {
                "uri": "newsletters",
                "url": "/newsletters",
                "method": "GET"
            },
            {
                "uri": "newsletters",
                "url": "/newsletters",
                "method": "DELETE"                
            }
        ]
    }
    
@app.delete('/newsletters')
def delete_newsletters():
    newsletters.delete_all()
    return {}

@app.get('/newsletters')
def get_newsletters():
    newsletters_filtered = []
    title_filter = request.args.get('title', None)
    if title_filter:
        title_args=f'&title={title_filter}'
        newsletters_filtered = newsletters.filter_by_title(title_filter)
    else:
        title_args=''
        newsletters_filtered = newsletters.get_all()
    newsletters_response = []
    page_requested = int(request.args.get('page', 1))
    newsletters_per_page = int(request.args.get('page_size', 10))
    start_index = (page_requested - 1) * newsletters_per_page
    end_index = start_index + newsletters_per_page
    for newsletter in newsletters_filtered[start_index:end_index]:
        newsletters_response.append(build_newsletter_json(newsletter))
    
    response = {
            "newsletters": newsletters_response,
            "resources": [
                {
                    "uri": page_requested,
                    "url": f"/newsletters?page={page_requested}&page_size={newsletters_per_page}{title_args}",
                    "method": "GET"
                }                
            ]
        }
    max_nb_pages = max(ceil(len(newsletters_filtered) / newsletters_per_page), 1)
    if page_requested < max_nb_pages:
        response["resources"].append(
                    {
                        "uri": page_requested + 1,
                        "url": f"/newsletters?page={page_requested + 1}&page_size={newsletters_per_page}{title_args}",
                        "method": "GET"
                    }
        )
    return response

@app.get('/newsletters/<int:newsletter_id>/news')
def get_news_from_newsletter(newsletter_id):
    newsletter = newsletters.filter_by_id(newsletter_id)
    return newsletter.to_json()["news"]  

@app.get('/newsletters/<int:newsletter_id>')
def get_newsletters_with_id(newsletter_id):
    newsletter = newsletters.filter_by_id(newsletter_id)
    return build_newsletter_json(newsletter)


@app.delete('/newsletters/<int:newsletter_id>')
def delete_newsletters_with_id(newsletter_id):
    newsletters.delete(newsletter_id)
    return {}

@app.post('/newsletters')
def create_newsletters():
    request_body = request.get_json()
    title = request_body["title"]
    newsletter = Newsletter(id=newsletters.next_id(), title=title)
    newsletters.add(newsletter)
    return newsletter.to_json_simple()

@app.post('/newsletters/<int:newsletter_id>/news')
def create_news(newsletter_id):
    title = request.get_json()["title"]
    post_number = random.randint(0, 100)
    response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_number}')
    response_json = response.json()
    content = response_json["body"]

    newsletter = next(filter(
                build_filter_newsletter(newsletter_id),
                newsletters
            ))
    news = {
        "news_id": len(newsletter["news"]),
        "news_title": title,
        "news_content": content
    }    
    newsletter["news"].append(news)
    return newsletter
