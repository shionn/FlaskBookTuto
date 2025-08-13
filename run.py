from webapp import webapp
from waitress import serve

if __name__ == '__main__':
	# pour dev localhost:5000
	webapp.run(debug=True)
	# pour prod localhost:80
	serve(webapp, host="0.0.0.0", port=80)