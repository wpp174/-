from app import create_app, db
from app.models import User

# 创建应用实例
app = create_app()

# 使用应用上下文
with app.app_context():
    # 创建数据库表
    db.create_all()
    
    # 检查是否已存在管理员用户
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        # 创建管理员用户
        admin = User(username='admin', email='admin@example.com', role=1)
        admin.password = 'admin123'
        
        # 添加到数据库并提交
        db.session.add(admin)
        db.session.commit()
        
        print('管理员用户创建成功：')
        print('用户名: admin')
        print('密码: admin123')
    else:
        print('管理员用户已存在')
