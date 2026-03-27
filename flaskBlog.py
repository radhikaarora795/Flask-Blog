from flask import Flask,render_template, url_for
app=Flask(__name__) 

# list of dictionaries, each dictionary represents a blog post
posts=[
    {
        'author':'xyz',
        'title':'blog post 1',
        'content':'first post content',
        'date_posted':'19 march 2026'
    },
    {
        'author':'abc',
        'title':'blog post 2',
        'content':'second post content',
        'date_posted':'20 march 2026'
    }
]

# a route is basically the URL path that decides what code runs when someone visits a specific page.
@app.route("/")  # for home page
@app.route("/home")
def home():
    return render_template('home.html',posts=posts)

@app.route("/about")
def about():
    return render_template('about.html',title='About')

if(__name__ == '__main__'):
    app.run(debug=True)