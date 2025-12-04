# 数据要素与舆情分析平台

## 项目描述

数据要素与舆情分析平台是一个基于Flask框架开发的Web应用，旨在聚合全网数据，助力企业精准决策。

## 技术栈

- Python 3.11
- Flask - Web框架
- Flask-SQLAlchemy - ORM数据库操作
- Flask-Migrate - 数据库迁移管理
- Flask-Login - 用户认证管理
- LayUI - 前端UI框架
- SQLite - 数据库

## 项目结构

```
text2/
├── app/                  # 应用核心代码
│   ├── __init__.py       # 应用初始化
│   ├── admin.py          # 管理员功能
│   ├── auth.py           # 用户认证
│   ├── models.py         # 数据模型
│   └── routes.py         # 路由定义
├── instance/             # 实例配置
│   └── app.db            # SQLite数据库文件
├── migrations/           # 数据库迁移文件
├── static/               # 静态资源
│   └── layui-v2.13.2/    # LayUI框架
├── templates/            # 模板文件
│   ├── admin/            # 管理员页面模板
│   ├── auth/             # 认证页面模板
│   ├── base.html         # 基础模板
│   ├── index.html        # 首页
│   ├── dashboard.html    # 仪表盘
│   ├── reports.html      # 报告页面
│   └── about.html        # 关于页面
├── .env                  # 环境变量配置
├── create_admin.py       # 创建管理员用户脚本
├── requirements.txt      # 项目依赖
├── run.py                # 应用入口
└── README.md             # 项目说明文档
```

## 安装说明

### 环境要求

- Python 3.11+
- pip

### 安装步骤

1. 克隆项目代码

2. 创建虚拟环境
   ```bash
   python -m venv venv
   ```

3. 激活虚拟环境
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```

5. 配置环境变量
   编辑 `.env` 文件，设置以下环境变量：
   ```
   # 应用配置
   FLASK_APP=app
   FLASK_ENV=development
   SECRET_KEY=your-secret-key-here

   # 数据库配置
   DATABASE_URL=sqlite:///app.db

   # 其他配置
   DEBUG=True
   TESTING=False
   ```

6. 初始化数据库
   ```bash
   # 方法一：直接运行应用自动创建
   python run.py
   
   # 方法二：使用Flask-Migrate
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

7. 创建管理员用户
   ```bash
   python create_admin.py
   ```

## 使用方法

### 启动开发服务器

```bash
python run.py
```

应用将在 http://127.0.0.1:5000 运行

### 运行测试

```bash
pytest
```

## 功能介绍

### 1. 用户认证
- 登录/登出功能
- 用户注册
- 密码加密存储

### 2. 仪表盘
- 数据可视化图表
- 关键指标统计
- 最新报告展示

### 3. 管理员功能
- 用户管理（增删改查）
- 角色管理
- 系统设置

### 4. 响应式设计
- 适配桌面端、平板和移动端
- 多断点设计

## 路由结构

- `/` - 首页
- `/login` - 登录页面
- `/register` - 注册页面
- `/logout` - 登出
- `/dashboard` - 仪表盘（需要登录）
- `/reports` - 报告页面（需要登录）
- `/about` - 关于页面
- `/admin/*` - 管理员功能（需要管理员权限）

## 数据模型

- User - 用户模型
  - id: 用户ID
  - username: 用户名
  - email: 邮箱
  - password_hash: 密码哈希
  - role: 角色（0:普通用户，1:管理员）

## 开发规范

- 遵循PEP 8代码规范
- 编写单元测试
- 使用Git进行版本控制

## 注意事项

1. 本项目使用SQLite作为数据库，适合开发和测试环境。生产环境建议使用PostgreSQL或MySQL。
2. 请确保在生产环境中设置强密码和安全的SECRET_KEY。
3. 定期备份数据库文件。

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License
