import re
from math import ceil

from flask import Flask, request
import requests
import random
#TODO: add requests module to call external API

app = Flask(__name__)

newsletters = []

def build_newsletter_json(newsletter):
    newsletter_id = newsletter["newsletter_id"]
    return {
            "newsletter_id": newsletter_id,
            "newsletter_title": newsletter["newsletter_title"],
            "news": {
                "resources": {
                    "uri": "news",
                    "url": f"/newsletters/{newsletter_id}/news",
                    "method": "GET"
                }
            },
            "resources": [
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
        }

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
    newsletters.clear()
    return {}

@app.get('/newsletters')
def get_newsletters():
    newsletters_filtered = []
    title_filter = request.args.get('title', None)
    if title_filter:
        title_args=f'&title={title_filter}'
        for newsletter in newsletters:
            if re.search(title_filter, newsletter["newsletter_title"]):
                newsletters_filtered.append(newsletter)
    else:
        title_args=''
        newsletters_filtered = newsletters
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
    newsletter = next(filter(
                    build_filter_newsletter(newsletter_id),
                    newsletters
                ))
    return newsletter["news"]    

# Option 2
def build_filter_newsletter(newsletter_id):
    def filter_newsletter(newsletter):
        return newsletter["newsletter_id"] == newsletter_id
    return filter_newsletter

# Option 3 with for and if

@app.get('/newsletters/<int:newsletter_id>')
def get_newsletters_with_id(newsletter_id):
    newsletter = next(filter(
                    build_filter_newsletter(newsletter_id),
                    newsletters
                ))
    return build_newsletter_json(newsletter)
    # return list(filter(lambda: newsletter : newsletter["newsletter_id"] == newsletter_id, newsletters))

@app.delete('/newsletters/<int:newsletter_id>')
def delete_newsletters_with_id(newsletter_id):
    newsletter = next(filter(
                build_filter_newsletter(newsletter_id),
                newsletters
                ), None)
    if newsletter:
        newsletters.remove(newsletter)
    return {}

#TODO: new route to create newsletter (POST with body data in json), see https://flask.palletsprojects.com/en/stable/api/#flask.Request.get_json
#TODO: new route to create news linked to a newsletter (POST with body data in json)
#use jsonplaceholder to supply news_content with body of random posts

@app.post('/newsletters')
def create_newsletters():
    request_body = request.get_json()
    title = request_body["title"]
    newsletter = {
        "newsletter_title": title,
        "newsletter_id": len(newsletters),
        "news": []
    }
    newsletters.append(newsletter)
    return newsletter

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
