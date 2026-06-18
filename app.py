from flask import Flask
from config import Config
from backend.models.database import Database
import atexit

def create_app():

    app = Flask(__name__)
    
    app.config.from_object(Config)
    
    db = Database()
    
    atexit.register(db.close)

    from backend.routes.main_routes import main_bp, init_db
    init_db(db)
    app.register_blueprint(main_bp)
    
    return app

app = create_app()

if __name__ == '__main__':
    # .env 설정을 바탕으로 실행 (DEBUG 모드 반영)
    app.run(host='0.0.0.0', port=5000, debug=app.config['DEBUG'])