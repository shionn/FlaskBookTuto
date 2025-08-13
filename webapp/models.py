from webapp import db

# SQLAlchemy permet de creer des objets qui représente les enregistrements en base
class Book(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	name = db.Column(db.String(200))