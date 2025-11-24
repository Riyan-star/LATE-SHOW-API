import pytest
from server.models import Episode, Guest, Appearance

@pytest.fixture(scope='module')
def setup_database(test_client):
    with test_client.application.app_context():
        from server.extensions import db
        db.create_all()
        ep1 = Episode(date="1/11/99", number=1)
        ep2 = Episode(date="1/12/99", number=2)
        guest1 = Guest(name="Michael J. Fox", occupation="actor")
        guest2 = Guest(name="Sandra Bernhard", occupation="Comedian")
        db.session.add_all([ep1, ep2, guest1, guest2])
        db.session.commit()
        appearance = Appearance(rating=4, episode=ep1, guest=guest1)
        db.session.add(appearance)
        db.session.commit()
        yield
        db.drop_all()

def test_index_route(test_client):
    response = test_client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data == {"message": "Welcome to the Late Show API"}

def test_get_all_episodes(test_client, setup_database):
    response = test_client.get('/episodes')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 2


def test_get_single_episode_found(test_client, setup_database):
    response = test_client.get('/episodes/1')
    assert response.status_code == 200
    data = response.get_json()
    assert data['id'] == 1
    assert 'appearances' in data

def test_get_single_episode_not_found(test_client, setup_database):
    response = test_client.get('/episodes/999')
    assert response.status_code == 404
    data = response.get_json()
    assert 'error' in data

def test_delete_episode_found(test_client, setup_database):
    response = test_client.delete('/episodes/2')
    assert response.status_code == 204

def test_delete_episode_not_found(test_client, setup_database):
    response = test_client.delete('/episodes/999')
    assert response.status_code == 404

def test_get_all_guests(test_client, setup_database):
    response = test_client.get('/guests')
    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 2

def test_post_appearance_valid(test_client, setup_database):
    new_appearance = {
        "rating": 5,
        "episode_id": 1,
        "guest_id": 2
    }
    response = test_client.post('/appearances', json=new_appearance)
    assert response.status_code == 201
    data = response.get_json()
    assert data['rating'] == 5
    assert 'episode' in data and 'guest' in data

def test_post_appearance_invalid_rating(test_client, setup_database):
    new_appearance = {
        "rating": 10,
        "episode_id": 1,
        "guest_id": 2
    }
    response = test_client.post('/appearances', json=new_appearance)
    assert response.status_code == 400
    data = response.get_json()
    assert 'errors' in data
