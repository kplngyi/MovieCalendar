#!/bin/bash
# Cloudflare Workers 部署脚本

set -e

echo "🚀 开始部署到 Cloudflare Workers..."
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

# 创建或获取 KV 命名空间
echo "📦 设置 KV 命名空间..."

# 检查是否已有 KV namespace
KV_ID=$(wrangler kv:namespace list | grep "MOVIES_KV" | awk '{print $2}' | tr -d '"' || echo "")

if [ -z "$KV_ID" ]; then
    echo "创建新的 KV 命名空间..."
    KV_OUTPUT=$(wrangler kv:namespace create MOVIES_KV)
    KV_ID=$(echo "$KV_OUTPUT" | grep -oE 'id = "[^"]*"' | cut -d'"' -f2)
    echo "✅ KV 命名空间已创建: $KV_ID"
    
    # 更新 wrangler.toml
    sed -i.bak "s/id = \"\"/id = \"$KV_ID\"/" wrangler.toml && rm wrangler.toml.bak
else
    echo "✅ 使用现有 KV 命名空间: $KV_ID"
fi

echo ""

# 上传电影数据到 KV
echo "📤 上传电影数据到 KV..."
if [ -f "data/movies.json" ]; then
    wrangler kv:key put --namespace-id="$KV_ID" "movies" --path="data/movies.json"
    echo "✅ 电影数据已上传"
else
    echo "⚠️  警告: 未找到 data/movies.json"
fi

echo ""

# 部署 Workers
echo "🚢 部署 Workers..."
wrangler deploy

echo ""
echo "✅ 部署成功！"
echo ""
echo "🌐 访问地址:"
wrangler deployments list --limit 1 | grep "https://"
echo ""
echo "📝 后续步骤:"
echo "1. 访问上面的 URL 测试 Workers"
echo "2. 运行 ./deploy-pages.sh 部署前端到 Cloudflare Pages"
echo "3. 在 Cloudflare Dashboard 配置自定义域名（可选）"
echo ""
