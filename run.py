from app import create_app, db
from app.models import User
import logging

# 配置日志
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = create_app()

# 打印模板目录配置
logger.debug(f"模板目录: {app.template_folder}")
logger.debug(f"项目根目录: {app.root_path}")
logger.debug(f"应用实例路径: {app.instance_path}")

if __name__ == '__main__':
    # 创建数据库表
    with app.app_context():
        db.create_all()
    
    # 启动应用
    app.run(debug=True)