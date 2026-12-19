from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Game(db.Model):
    __tablename__ = 'games'
    id = db.mapped_column(db.Integer, primary_key=True)
    title = db.mapped_column(db.String(200), nullable=False)
    year = db.mapped_column(db.Integer, nullable=False)
    description = db.mapped_column(db.String(200), nullable=False)
    genre = db.mapped_column(db.String(200), nullable=False)
    image_url = db.mapped_column(db.String(500))

    # Added cascade deleting as I discovered delete a game already in a list was blocked
    gamelist_entry = db.relationship('GameList',back_populates='game', cascade='all, delete-orphan')
    game_platforms = db.relationship('GamePlatform', back_populates='game', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Game {self.title}>'


class User(db.Model):
    __tablename__ = 'users'

    id = db.mapped_column(db.Integer, primary_key=True)
    name = db.mapped_column(db.String(100), nullable=False)
    email = db.mapped_column(db.String(150), unique=True, nullable=False)

    game_list = db.relationship('GameList', back_populates='user')

    def __repr__(self):
        return f'<User {self.name}>'




class GameList(db.Model):
    __tablename__ = 'game_list'

    id = db.mapped_column(db.Integer, primary_key=True)

    user_id = db.mapped_column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    game_id = db.mapped_column(db.Integer, db.ForeignKey('games.id'), nullable=False)
    
    # New entries start as 'Backlog' unless a status is given
    status = db.mapped_column(db.String(50), default='Backlog')

    rating = db.mapped_column(db.Integer)
    review = db.mapped_column(db.Text)

    user = db.relationship('User', back_populates='game_list')
    game = db.relationship('Game', back_populates='gamelist_entry')

    def __repr__(self):
        return f'<GameList {self.game_id}>'

    
class Platform(db.Model):
    __tablename__ = 'platforms'

    id = db.mapped_column(db.Integer, primary_key=True)
    name = db.mapped_column(db.String(100), unique=True, nullable=False)

    game_platforms = db.relationship('GamePlatform', back_populates='platform')

    def __repr__(self):
        return f'<Platform {self.name}>'

# This is for the many games to many platforms relationship
class GamePlatform(db.Model):
    __tablename__ = 'game_platforms'

    game_id = db.mapped_column(db.Integer, db.ForeignKey('games.id'), primary_key=True)
    platform_id = db.mapped_column(db.Integer, db.ForeignKey('platforms.id'), primary_key=True)

    game = db.relationship('Game', back_populates='game_platforms')
    platform = db.relationship('Platform', back_populates='game_platforms')
