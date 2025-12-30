#!/bin/bash
# Cloudflare Pages 部署脚本

set -e

echo "🚀 开始部署前端到 Cloudflare Pages..."
echo ""

# 检查 wrangler 是否安装
if ! command -v wrangler &> /dev/null; then
    echo "❌ 错误: 未找到 wrangler CLI"
    echo "请先安装: npm install -g wrangler"
    exit 1
fi

# 检查是否已登录
echo "📝 检查登录状态..."
if ! wrangler whoami &> /dev/null; then
    echo "🔐 请先登录 Cloudflare:"
    wrangler login
fi

echo "✅ 已登录"
echo ""

# 询问 Workers URL
echo "请输入您的 Workers URL (例如: https://movie-calendar.your-account.workers.dev):"
read -r WORKERS_URL

if [ -z "$WORKERS_URL" ]; then
    echo "❌ 错误: Workers URL 不能为空"
    exit 1
fi

# 创建临时目录用于部署
DEPLOY_DIR="./deploy_temp"
rm -rf "$DEPLOY_DIR"
mkdir -p "$DEPLOY_DIR"

echo "📦 准备部署文件..."

# 复制 static 目录内容
cp -r static/* "$DEPLOY_DIR/"

# 创建 _redirects 文件用于 API 路由
cat > "$DEPLOY_DIR/_redirects" << EOF
# API 路由重定向到 Workers
/api/* $WORKERS_URL/api/:splat 200
/calendar.ics $WORKERS_URL/calendar.ics 200
EOF

echo "✅ 部署文件准备完成"
echo ""

# 部署到 Pages
echo "🚢 部署到 Cloudflare Pages..."
PROJECT_NAME="movie-calendar"

npx wrangler pages deploy "$DEPLOY_DIR" --project-name="$PROJECT_NAME"

echo ""
echo "✅ 部署成功！"
echo ""
echo "🌐 您的应用已部署到 Cloudflare Pages"
echo "📝 后续步骤:"
echo "1. 访问 Cloudflare Dashboard 查看部署状态"
echo "2. 配置自定义域名（可选）"
echo "3. 测试应用功能"
echo ""
echo "🧹 清理临时文件..."
rm -rf "$DEPLOY_DIR"
echo "✅ 完成！"
