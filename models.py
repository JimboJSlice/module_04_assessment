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


class User(db.Model):
    __tablename__ = 'users'

    id = db.mapped_column(db.Integer, primary_key=True)
    name = db.mapped_column(db.String(100), nullable=False)
    email = db.mapped_column(db.String(150), unique=True, nullable=False)

    def __repr__(self):
        return f'<User {self.name}>'



class GameList(db.Model):
    __tablename__ = 'game_list'

    id = db.mapped_column(db.Integer, primary_key=True)

    user_id = db.mapped_column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    game_id = db.mapped_column(
        db.Integer,
        db.ForeignKey('games.id'),
        nullable=False
    )

    status = db.mapped_column(
        db.String(50),
        default='Backlog'
    )

    rating = db.mapped_column(db.Integer)
    review = db.mapped_column(db.Text)

    def __repr__(self):
        return f'<GameList {self.game_id}>'

