# 快速部署指南

你已经创建了仓库 `elvafan2021/producthunt-daily-report`，现在需要完成以下步骤：

## 步骤 1: 上传代码到 GitHub

### 方法 A: 使用 Git 命令行（推荐）

```bash
cd outputs
git init
git branch -m main
git add .
git commit -m "Initial commit: Product Hunt Daily Report automation"
git remote add origin https://github.com/elvafan2021/producthunt-daily-report.git
git push -u origin main
```

如果需要认证，GitHub 会提示你输入用户名和 Personal Access Token。

### 方法 B: 通过 GitHub 网页上传

1. 访问 https://github.com/elvafan2021/producthunt-daily-report
2. 点击 "uploading an existing file"
3. 将以下文件拖拽到页面：
   - `producthunt_daily_report.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
4. 创建 `.github/workflows/` 目录
5. 上传 `daily-report.yml` 到该目录

## 步骤 2: 配置 GitHub Secrets ⚠️ 重要

1. 进入仓库页面: https://github.com/elvafan2021/producthunt-daily-report
2. 点击 **Settings**（设置）
3. 左侧菜单选择 **Secrets and variables** > **Actions**
4. 点击 **New repository secret** 添加以下 4 个密钥：

### Secret 1: AGENT_WORKER_BASE_URL
```
Name: AGENT_WORKER_BASE_URL
Value: https://happycapy.ai
```

### Secret 2: AGENT_WORKER_SECRET
```
Name: AGENT_WORKER_SECRET
Value: [需要从 Capy 平台获取生产环境密钥]
```
⚠️ **注意**: 当前开发环境的密钥不能用于生产。请联系 Capy 平台管理员获取正式密钥。

### Secret 3: RECIPIENT_EMAIL
```
Name: RECIPIENT_EMAIL
Value: alanzyb@gmail.com
```

### Secret 4: CAPY_USER_EMAIL_ALIAS
```
Name: CAPY_USER_EMAIL_ALIAS
Value: Arina@capymail.ai
```

## 步骤 3: 启用 GitHub Actions

1. 点击仓库顶部的 **Actions** 标签
2. 如果看到提示，点击 **I understand my workflows, go ahead and enable them**
3. 你应该能看到 "Product Hunt Daily Report" workflow

## 步骤 4: 测试运行

1. 在 **Actions** 页面
2. 点击左侧的 "Product Hunt Daily Report"
3. 点击右侧的 **Run workflow** 下拉按钮
4. 点击绿色的 **Run workflow** 确认
5. 等待几秒后刷新页面
6. 点击运行记录查看详细日志
7. 确认邮件发送成功

## 步骤 5: 验证邮件接收

检查邮箱 `alanzyb@gmail.com`，应该收到标题为 "Product Hunt 前10产品每日报告 - [日期]" 的邮件。

## 定时任务说明

设置完成后，系统会在每天 **北京时间晚上 9:00** 自动发送报告。

- **首次运行**: 今晚 21:00（如果在此之前设置完成）
- **后续运行**: 每天 21:00
- **时区**: 北京时间 UTC+8

## 如何修改执行时间

编辑 `.github/workflows/daily-report.yml` 文件，修改 cron 表达式：

```yaml
schedule:
  - cron: '0 13 * * *'  # UTC 13:00 = 北京时间 21:00
```

时间对照：
- 早上 8:00 = `'0 0 * * *'`
- 中午 12:00 = `'0 4 * * *'`
- 晚上 9:00 = `'0 13 * * *'`（当前设置）

## 获取生产环境密钥

当前的 `AGENT_WORKER_SECRET` 是开发环境密钥，需要替换为生产环境密钥。

**如何获取**:
1. 联系 Capy 平台管理员
2. 说明需要用于 GitHub Actions 自动化
3. 获取后在 GitHub Secrets 中更新 `AGENT_WORKER_SECRET`

## 故障排查

### 问题 1: Workflow 没有自动运行
- 确保仓库是公开的
- 检查 Actions 是否已启用
- GitHub Actions 定时任务可能有最多 15 分钟延迟

### 问题 2: 邮件未收到
- 检查 Actions 运行日志
- 验证所有 Secrets 配置正确
- 检查垃圾邮件文件夹

### 问题 3: API 认证失败
- 确认 `AGENT_WORKER_SECRET` 是生产环境密钥
- 验证 `AGENT_WORKER_BASE_URL` 为 `https://happycapy.ai`

## 完成检查清单

- [ ] 代码已上传到 GitHub
- [ ] 配置了 4 个 GitHub Secrets
- [ ] 启用了 GitHub Actions
- [ ] 手动测试运行成功
- [ ] 收到测试邮件
- [ ] 等待今晚 21:00 验证自动运行

---

**仓库地址**: https://github.com/elvafan2021/producthunt-daily-report

如有问题，请查看 README.md 或检查 GitHub Actions 运行日志。
