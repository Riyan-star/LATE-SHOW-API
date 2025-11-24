import pytest
from server.models import Episode, Guest, Appearance
from server.app import db

def test_model_creation_and_relationships(test_client):
    ep = Episode(date="10/10/20", number=10)
    guest = Guest(name="Test Guest", occupation="Tester")
    appearance = Appearance(rating=5, episode=ep, guest=guest)

    db.session.add_all([ep, guest, appearance])
    db.session.commit()

    assert ep.appearances[0] == appearance
    assert guest.appearances[0] == appearance
    assert appearance.episode == ep
    assert appearance.guest == guest

def test_rating_validation(test_client):
    ep = Episode(date="10/10/20", number=10)
    guest = Guest(name="Test Guest", occupation="Tester")

    with pytest.raises(ValueError):
        bad_appearance = Appearance(rating=6, episode=ep, guest=guest)
        db.session.add(bad_appearance)
        db.session.commit()

def test_cascade_delete(test_client):
    ep = Episode(date="10/10/20", number=10)
    guest = Guest(name="Test Guest", occupation="Tester")
    appearance = Appearance(rating=4, episode=ep, guest=guest)

    db.session.add_all([ep, guest, appearance])
    db.session.commit()

    db.session.delete(ep)
    db.session.commit()

    assert Appearance.query.filter_by(id=appearance.id).first() is None
