from models import db, User, Platform

def seed_demo_user():

    demo_user = User.query.filter_by(email='demo@example.com').first()

    if not demo_user:
        demo_user = User(
            name='Demo User',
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