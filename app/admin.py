from flask import Blueprint, render_template, redirect, url_for, request, flash, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import User
from werkzeug.security import generate_password_hash
import os
import uuid

# 创建管理员蓝图
admin_bp = Blueprint('admin', __name__, template_folder='templates')


# 管理员权限检查装饰器
from functools import wraps

def admin_required(func):
    @wraps(func)
    @login_required
    def decorated_function(*args, **kwargs):
        if not current_user.is_admin():
            flash('您没有权限访问此页面')
            return redirect(url_for('main.index'))
        return func(*args, **kwargs)
    return decorated_function


@admin_bp.route('/user-management')
@admin_required
def user_management():
    """用户管理页面"""
    users = User.query.all()
    return render_template('admin/user_management.html', users=users)

@admin_bp.route('/user-data')
@admin_required
def user_data():
    """获取用户数据接口"""
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    
    users = User.query.paginate(page=page, per_page=limit)
    
    data = {
        "code": 0,
        "msg": "",
        "count": users.total,
        "data": [
            {
                "id": user.id,
                "username": user.username,
                "role": "管理员" if user.is_admin() else "普通用户",
                "create_time": user.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for user in users.items
        ]
    }
    
    return jsonify(data)

@admin_bp.route('/add-user', methods=['POST'])
@admin_required
def add_user():
    """添加用户接口"""
    username = request.form.get('username')
    password = request.form.get('password')
    role = request.form.get('role')
    
    if not username or not password:
        return jsonify({"code": 1, "msg": "用户名和密码不能为空"})
    
    # 检查用户名是否已存在
    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        return jsonify({"code": 1, "msg": "用户名已存在"})
    
    # 创建新用户
    new_user = User(username=username, password=password)
    
    # 设置角色
    if role == 'admin':
        new_user.role = 1
    else:
        new_user.role = 0
    
    db.session.add(new_user)
    db.session.commit()
    
    return jsonify({"code": 0, "msg": "添加用户成功"})

@admin_bp.route('/edit-user', methods=['POST'])
@admin_required
def edit_user():
    """编辑用户接口"""
    user_id = request.form.get('id')
    username = request.form.get('username')
    role = request.form.get('role')
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({"code": 1, "msg": "用户不存在"})
    
    # 检查用户名是否已存在（排除当前用户）
    existing_user = User.query.filter(User.username == username, User.id != user_id).first()
    if existing_user:
        return jsonify({"code": 1, "msg": "用户名已存在"})
    
    user.username = username
    user.role = 1 if role == 'admin' else 0
    
    db.session.commit()
    
    return jsonify({"code": 0, "msg": "编辑用户成功"})

@admin_bp.route('/delete-user', methods=['POST'])
@admin_required
def delete_user():
    """删除用户接口"""
    user_id = request.form.get('id')
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({"code": 1, "msg": "用户不存在"})
    
    # 不能删除自己
    if user.id == current_user.id:
        return jsonify({"code": 1, "msg": "不能删除当前登录用户"})
    
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({"code": 0, "msg": "删除用户成功"})

@admin_bp.route('/role-management')
@admin_required
def role_management():
    """角色管理页面"""
    users = User.query.all()
    return render_template('admin/role_management.html', users=users)

@admin_bp.route('/role-data')
@admin_required
def role_data():
    """获取角色数据接口"""
    users = User.query.all()
    
    data = {
        "code": 0,
        "msg": "",
        "count": len(users),
        "data": [
            {
                "id": user.id,
                "username": user.username,
                "role": "管理员" if user.is_admin() else "普通用户",
                "create_time": user.created_at.strftime('%Y-%m-%d %H:%M:%S')
            } for user in users
        ]
    }
    
    return jsonify(data)

@admin_bp.route('/update-role', methods=['POST'])
@admin_required
def update_role():
    """更新用户角色接口"""
    user_id = request.form.get('user_id')
    new_role = request.form.get('new_role')
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({"code": 1, "msg": "用户不存在"})
    
    # 不能修改自己的角色
    if user.id == current_user.id:
        return jsonify({"code": 1, "msg": "不能修改当前登录用户的角色"})
    
    user.role = 1 if new_role == 'admin' else 0
    db.session.commit()
    
    return jsonify({"code": 0, "msg": "角色更新成功"})

@admin_bp.route('/system-settings')
@admin_required
def system_settings():
    """系统设置页面"""
    # 这里可以从配置文件或数据库中获取系统设置
    app_name = "政企智能舆情分析报告生成智能体应用系统"
    logo_url = ""
    return render_template('admin/system_settings.html', app_name=app_name, logo_url=logo_url)

@admin_bp.route('/save-settings', methods=['POST'])
@admin_required
def save_settings():
    """保存系统设置接口"""
    app_name = request.form.get('app_name')
    logo = request.files.get('logo')
    
    # 这里可以将设置保存到数据库或配置文件中
    # 为了简化，我们暂时只返回成功消息
    
    if logo:
        # 保存LOGO文件
        ext = os.path.splitext(logo.filename)[1]
        filename = f"logo_{uuid.uuid4()}{ext}"
        upload_path = os.path.join(os.getcwd(), 'static', 'uploads', filename)
        
        # 确保上传目录存在
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        
        logo.save(upload_path)
        logo_url = f"/static/uploads/{filename}"
        # 这里可以将logo_url保存到数据库或配置文件中
    
    return jsonify({"code": 0, "msg": "系统设置保存成功"})
