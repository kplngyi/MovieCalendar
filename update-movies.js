#!/usr/bin/env node
/**
 * 更新 Cloudflare KV 中的电影数据
 * 用法: node update-movies.js
 */

const fs = require('fs');
const { execSync } = require('child_process');

console.log('📤 更新 Cloudflare KV 中的电影数据...\n');

// 检查 movies.json 是否存在
const moviesFile = './data/movies.json';
if (!fs.existsSync(moviesFile)) {
  console.error('❌ 错误: 未找到 data/movies.json 文件');
  process.exit(1);
}

// 验证 JSON 格式
try {
  const data = JSON.parse(fs.readFileSync(moviesFile, 'utf8'));
  console.log(`✅ 找到 ${data.movies?.length || 0} 部电影\n`);
} catch (error) {
  console.error('❌ 错误: movies.json 格式不正确:', error.message);
  process.exit(1);
}

// 检查 wrangler
try {
  execSync('wrangler --version', { stdio: 'ignore' });
} catch (error) {
  console.error('❌ 错误: 未找到 wrangler CLI');
  console.error('请先安装: npm install -g wrangler');
  process.exit(1);
}

// 获取 KV namespace ID
let kvId;
try {
  const wranglerConfig = fs.readFileSync('./wrangler.toml', 'utf8');
  const match = wranglerConfig.match(/id\s*=\s*"([^"]+)"/);
  if (match && match[1]) {
    kvId = match[1];
  }
} catch (error) {
  console.error('❌ 错误: 无法读取 wrangler.toml');
  process.exit(1);
}

if (!kvId) {
  console.error('❌ 错误: 未在 wrangler.toml 中找到 KV namespace ID');
  console.error('请先运行: ./deploy-workers.sh');
  process.exit(1);
}

console.log(`📦 使用 KV Namespace: ${kvId}\n`);

// 上传数据
try {
  console.log('上传中...');
  execSync(`wrangler kv:key put --namespace-id="${kvId}" "movies" --path="${moviesFile}"`, {
    stdio: 'inherit'
  });
  console.log('\n✅ 电影数据更新成功！');
  console.log('\n💡 提示: 更改会立即生效，无需重新部署 Workers');
} catch (error) {
  console.error('\n❌ 上传失败:', error.message);
  process.exit(1);
}
