from flask import render_template, request, redirect, url_for

from webapp import webapp,db
from webapp.models import Book

@webapp.route('/')
def index():
	books = Book.query.order_by('name').all();
	return render_template('index.html', books = books)

@webapp.route('/add')
def openAddBook():
	return render_template('add.html')

@webapp.route('/add', methods=['POST'])
def submitAddBook():
	book = Book(name=request.form.get('name'))
	db.session.add(book)
	db.session.commit()
	#url_for prend en parametre le nom de la methode
	return redirect(url_for('index'))

@webapp.route('/remove/<id>')
def removeBook(id):
	Book.query.filter_by(id=id).delete()
	db.session.commit()
	return redirect(url_for('index'))

