from flask import request, jsonify
from flask_restful import Resource
from server.models import Episode, Guest, Appearance
from server.extensions import db
from sqlalchemy.exc import SQLAlchemyError

class EpisodesResource(Resource):
    def get(self):
        episodes = Episode.query.all()
        return jsonify([episode.to_dict() for episode in episodes])

class EpisodeResource(Resource):
    def get(self, episode_id):
        episode = Episode.query.get(episode_id)
        if episode is None:
            return {'error': 'Episode not found'}, 404
        return jsonify(episode.to_dict())

    def delete(self, episode_id):
        episode = Episode.query.get(episode_id)
        if episode is None:
            return {'error': 'Episode not found'}, 404
        try:
            db.session.delete(episode)
            db.session.commit()
            return '', 204
        except SQLAlchemyError as e:
            db.session.rollback()
            return {'error': str(e)}, 500

class GuestsResource(Resource):
    def get(self):
        guests = Guest.query.all()
        return jsonify([guest.to_dict() for guest in guests])

class AppearancesResource(Resource):
    def post(self):
        data = request.get_json()
        rating = data.get('rating')
        episode_id = data.get('episode_id')
        guest_id = data.get('guest_id')

        if rating is None or episode_id is None or guest_id is None:
            return {'errors': 'Missing required fields'}, 400

        if not (1 <= rating <= 5):
            return {'errors': 'Rating must be between 1 and 5 inclusive.'}, 400

        episode = Episode.query.get(episode_id)
        guest = Guest.query.get(guest_id)

        if episode is None or guest is None:
            return {'errors': 'Invalid episode_id or guest_id'}, 400

        appearance = Appearance(rating=rating, episode=episode, guest=guest)
        db.session.add(appearance)
        try:
            db.session.commit()
            return appearance.to_dict(), 201
        except SQLAlchemyError as e:
            db.session.rollback()
            return {'error': str(e)}, 500
