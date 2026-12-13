from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Game(db.Model):
    __tablename__ = 'games'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String(200), nullable=False)
    year = db.mapped_column(db.Integer, nullable=False)
    description = db.mapped_column(db.String(200), nullable=False)
    genre = db.mapped_column(db.String(200), nullable=False)

    def __repr__(self):
        return f'<Game {self.title}>'