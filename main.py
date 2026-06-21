from flask import Flask, render_template
import requests
from post import Post
BLOG_URL = "https://api.npoint.io/c790b4d5cab58020d391"

app = Flask(__name__)


all_post = requests.get(BLOG_URL).json()
post_list = []

for post in all_post:
    post_obj = Post(post["id"], post["title"],post["subtitle"], post["body"])
    post_list.append(post_obj)

@app.route('/')
def home():
    # use blog data
    return render_template("index.html", posts = post_list)

@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in post_list:
        if blog_post.id == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)



if __name__ == "__main__":
    app.run(debug=True)

