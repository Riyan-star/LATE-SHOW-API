from server.app import app, db
from server.models import Episode, Guest, Appearance

def seed_data():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Create episodes
        ep1 = Episode(date="1/11/99", number=1)
        ep2 = Episode(date="1/12/99", number=2)

        # Create guests
        guest1 = Guest(name="Michael J. Fox", occupation="actor")
        guest2 = Guest(name="Sandra Bernhard", occupation="Comedian")
        guest3 = Guest(name="Tracey Ullman", occupation="television actress")

        db.session.add_all([ep1, ep2, guest1, guest2, guest3])
        db.session.commit()

        # Create appearances
        app1 = Appearance(rating=4, episode=ep1, guest=guest1)
        app2 = Appearance(rating=3, episode=ep2, guest=guest2)
        app3 = Appearance(rating=5, episode=ep2, guest=guest3)

        db.session.add_all([app1, app2, app3])
        db.session.commit()

if __name__ == "__main__":
    seed_data()
    print("Database seeded!")
