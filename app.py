import os

from flask import Flask, render_template, request, redirect, url_for, flash

from models import Game, User, GameList, Platform, GamePlatform, db

from seed import seed_demo_user, seed_platforms, seed_games, seed_gamelist

app = Flask(__name__)  # Debug mode is on when started with `flask run --debug`
app.secret_key = 'SECRET'

if app.debug:
    # Locally, fall back to a SQLite file in the instance/ folder
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///games.db')
else:
    # When deployed, the database must be set explicitly
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

db.init_app(app)  # Connect the SQLAlchemy db object with the Flask app

#I've had issues trying to display the seeded user in Jinja, this is to make it available
@app.context_processor
def inject_demo_user():
    demo_user = User.query.filter_by(email='demo@example.com').first()
    return dict(demo_user=demo_user)

with app.app_context():
    db.create_all()  # Create any missing tables for all the models
    seed_demo_user()
    seed_platforms()
    seed_games()
    seed_gamelist()

genres = ['Action', 'Adventure', 'RPG', 'Strategy', 'Simulation', 'Sports', 'Racing', 'Fighting', 'Puzzle', 'Platformer', 'Shooter', 'Horror', 'Survival', 'Other']

@app.route('/')
def home():
    games = Game.query.all()
    platforms = Platform.query.all()
    demo_user = User.query.filter_by(email='demo@example.com').first()

    return render_template(
        'index.html',
        games=games,
        platforms=platforms,
        genres=genres,
    #just to display a demo user for the purposes of this project
        demo_user=demo_user
    )

@app.route('/game', methods=['POST'])
def add_game():

    game = Game(
        title=request.form['title'],
        description=request.form['description'],
        genre=request.form['genre'],
        year=int(request.form['year']),
        image_url=request.form.get('image_url') or None
    )

    db.session.add(game)
    db.session.flush()

    platform_ids = request.form.getlist('platform_ids')

    for platform_id in platform_ids:
        platform = db.session.get(Platform, int(platform_id))

        if platform:
            db.session.add(GamePlatform(
                game_id=game.id,
                platform_id=platform.id
            ))

    db.session.commit()

    return redirect(url_for('home'))


@app.route('/game/<int:game_id>', methods=['GET', 'POST'])
def edit_game(game_id):

    game = db.get_or_404(Game, game_id)
    platforms = Platform.query.all()

    if request.method == 'GET':
        return render_template(
            'edit.html',
            game=game,
            platforms=platforms,
            genres=genres,
        )

    game.title = request.form['title']
    game.description = request.form['description']
    game.genre = request.form['genre']
    game.year = int(request.form['year'])
    game.image_url = request.form.get('image_url') or None

    # remove all the old links, then re-add the ticked ones. 
    game.game_platforms.clear()

    platform_ids = request.form.getlist('platform_ids')

    for platform_id in platform_ids:
        platform = db.session.get(Platform, int(platform_id))

        if platform:
            game.game_platforms.append(
                GamePlatform(platform=platform)
            )

    db.session.commit()

    return redirect(url_for('home'))


@app.route('/game/<int:game_id>/delete', methods=['POST'])
def delete_game(game_id):
    game = db.get_or_404(Game, game_id)
    db.session.delete(game)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/gamelist')
def gamelist():

    # Filter tabs on the page (?status=Playing etc). Anything else shows everything
    filters = ['All', 'Backlog', 'Playing', 'Completed']
    current_status = request.args.get('status', 'All')

    # Only filter if the value is a known tab. Anything else shows everything + user input never goes into the query unchecked.
    query = GameList.query
    if current_status in filters and current_status != 'All':
        query = query.filter_by(status=current_status)

    entries = query.all()

    return render_template(
        'gamelist.html',
        entries=entries,
        filters=filters,
        current_status=current_status,
    )


@app.route('/game/<int:game_id>/add-to-gamelist', methods=['POST'])
def add_to_gamelist(game_id):

    game = db.get_or_404(Game, game_id)
    demo_user = User.query.filter_by(email='demo@example.com').first()

    # Duplicate check: pressing the button twice will not create two entries
    existing_entry = GameList.query.filter_by(
        game_id=game.id,
        user_id=demo_user.id
    ).first()

    if not existing_entry:
        db.session.add(GameList(
            game_id=game.id,
            user_id=demo_user.id,
            status='Backlog'
        ))

        db.session.commit()

        flash(f'{game.title} has been added to your Game List!', 'success')

    return redirect(url_for('gamelist'))

@app.route('/gamelist/<int:entry_id>', methods=['GET', 'POST'])
def edit_gamelist(entry_id):

    entry = db.get_or_404(GameList, entry_id)

    if request.method == 'GET':
        return render_template('edit_gamelist.html', entry=entry)

    entry.status = request.form['status']

    # An empty number field arrives as '' and int('') would raise an error, so store NULL instead
    rating = request.form['rating']
    entry.rating = int(rating) if rating else None

    entry.review = request.form['review']

    db.session.commit()

    return redirect(url_for('gamelist'))

@app.route('/gamelist/<int:entry_id>/delete', methods=['POST'])
def delete_gamelist(entry_id):

    entry = db.get_or_404(GameList, entry_id)

    db.session.delete(entry)
    db.session.commit()

    return redirect(url_for('gamelist'))

