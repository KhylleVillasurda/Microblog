from flask import render_template
from app import app

@app.route("/")
@app.route("/index")
def index():
	user = {'username': 'Tobey'}
	posts = [
    	{
    	'author':{'username':'Uncle Ruckus'},
    	'body': 'May I serve under a pure white american man'
    	},
    	{
    	'author':{'username':"Ak'sor"},
    	'body': 'Glory to the emperor'
    	}
	]
	return render_template('index.html', title='Home', user=user, posts=posts)
