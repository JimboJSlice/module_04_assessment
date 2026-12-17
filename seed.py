from models import db, User, Platform, Game, GameList

def seed_demo_user():

    demo_user = User.query.filter_by(email='demo@example.com').first()

    if not demo_user:
        demo_user = User(
            name='Yoni',
            email='demo@example.com'
        )

        db.session.add(demo_user)
        db.session.commit()

def seed_platforms():

    platforms = [
        'PC',
        'PlayStation 5',
        'PlayStation 4',
        'Xbox Series X/S',
        'Xbox One',
        'Nintendo Switch 1',
        'Nintendo Switch 2'
    ]

    for platform_name in platforms:

        existing_platform = Platform.query.filter_by(
            name=platform_name
        ).first()

        if not existing_platform:
            platform = Platform(name=platform_name)
            db.session.add(platform)

    db.session.commit()


def seed_games():

    games = [
            {
                'title': 'Elden Ring',
                'year': 2022,
                'genre': 'RPG',
                'description': 'An open-world action RPG set in a fantasy world.',
                'image_url': 'https://cdn.cloudflare.steamstatic.com/steam/apps/1245620/header.jpg'
            },
            {
                'title': 'The Legend of Zelda: Breath of the Wild',
                'year': 2017,
                'genre': 'Adventure',
                'description': 'Explore a vast open world as Link in this Zelda adventure.',
                'image_url': None
            },
            {
                'title': 'Stardew Valley',
                'year': 2016,
                'genre': 'Simulation',
                'description': 'Build a farm, meet the locals and explore the valley.',
                'image_url': 'https://cdn.cloudflare.steamstatic.com/steam/apps/413150/header.jpg'
            },
            {
                'title': 'Hades',
                'year': 2020,
                'genre': 'Action',
                'description': 'Fight your way out of the Underworld in this action roguelike.',
                'image_url': 'https://cdn.cloudflare.steamstatic.com/steam/apps/1145360/header.jpg'
            },
            {
                'title': 'Baldur’s Gate 3',
                'year': 2023,
                'genre': 'RPG',
                'description': 'An epic fantasy RPG with choices that shape your adventure.',
                'image_url': 'https://cdn.cloudflare.steamstatic.com/steam/apps/1086940/header.jpg'
            },
            {
                'title': 'Mario Kart 8 Deluxe',
                'year': 2017,
                'genre': 'Racing',
                'description': 'Race against friends and rivals in this classic kart racer.',
                'image_url': None
            },
            {
                'title': 'Minecraft',
                'year': 2011,
                'genre': 'Survival',
                'description': 'Explore, build and survive in a block-based world.',
                'image_url': None
            },
            {
                'title': 'Hollow Knight',
                'year': 2017,
                'genre': 'Platformer',
                'description': 'Explore a mysterious underground kingdom in this challenging adventure.',
                'image_url': 'https://cdn.cloudflare.steamstatic.com/steam/apps/367520/header.jpg'
            }
        ]
    
    for game_data in games:

        existing_game = Game.query.filter_by(
                title=game_data['title']
        ).first()

        if not existing_game:
            db.session.add(Game(**game_data))

    db.session.commit()

def seed_gamelist():

    demo_user = User.query.filter_by(
        email='demo@example.com'
    ).first()

    if not demo_user:
        print('Demo user not found. Seed the demo user first.')
        return

    # Find the games that have been added to the catalogue.
    gamelist_data = [
        {
            'title': 'Elden Ring',
            'status': 'Playing',
            'rating': None,
            'review': ''
        },
        {
            'title': 'Stardew Valley',
            'status': 'Completed',
            'rating': 9,
            'review': 'A relaxing and addictive game with lots to discover.'
        },
        {
            'title': 'Hades',
            'status': 'Completed',
            'rating': 10,
            'review': 'Fantastic gameplay, art style and soundtrack.'
        },
        {
            'title': 'Baldur’s Gate 3',
            'status': 'Backlog',
            'rating': None,
            'review': ''
        },
        {
            'title': 'Hollow Knight',
            'status': 'Backlog',
            'rating': None,
            'review': ''
        }
    ]

    for entry_data in gamelist_data:

        game = Game.query.filter_by(
            title=entry_data['title']
        ).first()

        if game:
            existing_entry = GameList.query.filter_by(
                user_id=demo_user.id,
                game_id=game.id
            ).first()

            if not existing_entry:
                new_entry = GameList(
                    user_id=demo_user.id,
                    game_id=game.id,
                    status=entry_data['status'],
                    rating=entry_data['rating'],
                    review=entry_data['review']
                )

                db.session.add(new_entry)

    db.session.commit()