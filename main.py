from flask import Flask

app = Flask(__name__)

# list of newsletters to init
# each newsletter has a title, an id and a list of news
# at startup, creates 2 newsletters, title template: title + id
# for each newsletter, creates 3 news
# news have title, id and content
newsletters = []

for newsletter_id in range(2):
    newsletter = {
        "newsletter_id": newsletter_id,
        "newsletter_title": f"Title {newsletter_id}",
        "news": []
    }
    for news_id in range(3):
        news = {
            "news_id": news_id,
            "news_title": f"News Title {news_id}",
            "news_content": f"Content of news {news_id}"
        }
        newsletter["news"].append(news)
    newsletters.append(newsletter)

print(newsletters)

# expected route: GET /newsletters
# expected route: GET /newsletters/<int:newsletter_id>
# expected route: GET /newsletters/<newsletter_id>/news

@app.get('/')
def index():
    return {
        "resources": [
            {
                "uri": "newsletters",
                "url": "/newsletters",
                "method": "GET"
            }
        ]
    }
    
@app.get('/newsletters')
def get_newsletters():
    return newsletters


# lambda newsletter: newsletter["newsletter_id"] == newsletter_id
# Option 2
def filter_newsletter(newsletter, newsletter_id):
    # use another function
    return newsletter["newsletter_id"] == newsletter_id

# Option 3
# index et opérateur []

# Option 4 with for and if

@app.get('/newsletters/<int:newsletter_id>')
def get_newsletters_with_id(newsletter_id):
    return list(
                filter(
                    filter_newsletter,
                    newsletters
                )
            )