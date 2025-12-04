from flask import Blueprint, render_template, request
from flask_login import login_required
from .spider import fetch_baidu_data

# 创建蓝图
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """首页路由"""
    return render_template('index.html')

@main_bp.route('/about')
def about():
    """关于页面路由"""
    return render_template('about.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    """数据报表页面路由"""
    return render_template('dashboard.html')

@main_bp.route('/reports')
@login_required
def reports():
    """最新报告页面路由"""
    return render_template('reports.html')

@main_bp.route('/spider', methods=['GET', 'POST'])
@login_required
def spider():
    """数据抓取页面路由"""
    results = []
    keyword = ''
    
    if request.method == 'POST':
        keyword = request.form.get('keyword', '')
        if keyword:
            results = fetch_baidu_data(keyword)
    
    return render_template('spider.html', results=results, keyword=keyword)