from flask import Flask, jsonify
from flask_restful import Api
from server.extensions import db, migrate
from server.resources import EpisodesResource, EpisodeResource, GuestsResource, AppearancesResource

def create_app(test_config=None):
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)
    api = Api(app)

    def register_resources(api_instance):
        print("Registering API resources...")
        api_instance.add_resource(EpisodesResource, '/episodes')
        api_instance.add_resource(EpisodeResource, '/episodes/<int:episode_id>')
        api_instance.add_resource(GuestsResource, '/guests')
        api_instance.add_resource(AppearancesResource, '/appearances')
        print("API resources registered.")

    register_resources(api)

    @app.route('/')
    def index():
        return jsonify({"message": "Welcome to the Late Show API"}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(port=5555, debug=True)
