from models import db, User

def seed_demo_user():

    demo_user = User.query.filter_by(email='demo@example.com').first()

    if not demo_user:
        demo_user = User(
            name='Demo User',
            email='demo@example.com'
        )

        db.session.add(demo_user)
        db.session.commit()