from flask import Flask, request

app = Flask(__name__)

# list of newsletters to init
# each newsletter has a title, an id and a list of news
# at startup, creates 2 newsletters, title template: title + id
# for each newsletter, creates 3 news
# news have title, id and content
newsletters = []

for newsletter_id in range(200):
    newsletter = {
        "newsletter_id": newsletter_id,
        "newsletter_title": f"Title {newsletter_id}",
        "news": []
    }
    for news_id in range(10):
        news = {
            "news_id": news_id,
            "news_title": f"News Title {news_id}",
            "news_content": f"Content of news {news_id}"
        }
        newsletter["news"].append(news)
    newsletters.append(newsletter)

print(newsletters)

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

# expected route: GET /newsletters
# expected route: GET /newsletters/<int:newsletter_id>
# expected route: GET /newsletters/<newsletter_id>/news

@app.get('/')
def index():
    #TODO: update the list of resources with delete, see https://flask.palletsprojects.com/en/stable/quickstart/#context-locals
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

#TODO: Split the list into several (10 items in each) parts and returns by default the first split
#TODO: Give a way to select the part to return into query parameter
#TODO: /newsletter?page=10 (cf https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object)
@app.get('/newsletters')
def get_newsletters():
    newsletters_response = []
#    newsletters[start_index:end_index]
    page_requested = int(request.args.get('page', 1))
    newsletters_per_page = int(request.args.get('page_size', 10))
    start_index = (page_requested - 1) * newsletters_per_page #TODO: depends on page_requested
    end_index = start_index + newsletters_per_page #TODO: depends on page_requested
    for newsletter in newsletters[start_index:end_index]:
        newsletters_response.append(build_newsletter_json(newsletter))
    
    # newsletters_response = list(map(lambda newsletter : {
    #         "newsletter_id": newsletter["newsletter_id"],
    #         "newsletter_title": newsletter["newsletter_title"],
    #         "news": "TODO how to get news"
    #     }, newsletters))
    #TODO: calculates max number of pages
    #TODO: includes the page size supplied
    return {
            "newsletters": newsletters_response,
            "resources": [
                {
                    "uri": page_requested,
                    "url": f"/newsletters?page={page_requested}&page_size={newsletters_per_page}",
                    "method": "GET"
                },
                {
                    "uri": page_requested + 1,
                    "url": f"/newsletters?page={page_requested + 1}&page_size={newsletters_per_page}",
                    "method": "GET"
                }                
            ]
        }

@app.get('/newsletters/<int:newsletter_id>/news')
def get_news_from_newsletter(newsletter_id):
    newsletter = next(filter(
                    build_filter_newsletter(newsletter_id),
                    newsletters
                ))
    #TODO: includes resources callable in news
    return newsletter["news"]    

# Option 2
def build_filter_newsletter(newsletter_id):
    def filter_newsletter(newsletter):
        return newsletter["newsletter_id"] == newsletter_id
    return filter_newsletter

# Option 3 with for and if

@app.get('/newsletters/<int:newsletter_id>')
def get_newsletters_with_id(newsletter_id):
    #TODO: how to delete a newsletter given the id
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
