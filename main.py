from flask import Flask

app = Flask(__name__)

# list of newsletters to init
# each newsletter has a title, an id and a list of news
# at startup, creates 10 newsletters, title template: title + id
# for each newsletter, creates 3 news
# news have title, id and content



# expected route: GET /newsletters
# expected route: GET /newsletters/<newsletter_id>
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
def newsletters():
    return {
        "newsletters": [
            {
                "title": ...,
                "resources": {
                    "uri": "...",
                    "url": "...",
                    "method": "..."
                }
            }
        ]
    }