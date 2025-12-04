from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# 创建数据库实例
db = SQLAlchemy()
# 创建迁移实例
migrate = Migrate()
# 创建登录管理器实例
login_manager = LoginManager()
login_manager.login_view = 'auth.login'  # 设置登录页面的路由
login_manager.login_message = '请先登录以访问该页面'


def create_app():
    """创建Flask应用实例"""
    # 确保应用根目录正确设置为项目根目录
    app = Flask(__name__, template_folder='../templates')
    
    # 配置应用
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 初始化扩展
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    # 注册蓝图
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    
    # 导入auth蓝图并注册
    from app.auth import auth_bp
    app.register_blueprint(auth_bp)
    
    # 添加管理员蓝图
    from app.admin import admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')
    
    return app