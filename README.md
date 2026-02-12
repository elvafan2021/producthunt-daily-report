# Product Hunt 每日报告自动化

自动获取 Product Hunt 每日前10产品并发送邮件报告。

## 功能特性

- 每天北京时间晚上 9:00 自动执行
- 获取 Product Hunt 当天前10名产品
- 包含产品的中文总结、分类、评分和测试建议
- 自动发送邮件到指定邮箱
- 完全免费（使用 GitHub Actions 公开仓库）

## 设置步骤

### 1. 创建 GitHub 仓库

在 GitHub 上创建一个新的**公开仓库**（推荐名称：`producthunt-daily-report`）

### 2. 上传文件

将以下文件上传到你的仓库根目录：

```
producthunt-daily-report/
├── .github/
│   └── workflows/
│       └── daily-report.yml
├── producthunt_daily_report.py
├── requirements.txt
└── README.md
```

### 3. 配置 GitHub Secrets

进入仓库的 **Settings** > **Secrets and variables** > **Actions**，添加以下 Secrets：

#### 必需的 Secrets：

1. **AGENT_WORKER_BASE_URL**
   - 值: `https://happycapy.ai` (生产环境) 或 `https://a0.samdy.site` (开发环境)
   - 说明: Worker API 的基础 URL

2. **AGENT_WORKER_SECRET**
   - 值: [需要从 Capy 平台获取]
   - 说明: Worker API 的认证密钥

3. **RECIPIENT_EMAIL**
   - 值: `alanzyb@gmail.com`
   - 说明: 接收邮件的邮箱地址

4. **CAPY_USER_EMAIL_ALIAS** (可选)
   - 值: [你的 Capy 邮箱别名，例如：`user123@capymail.ai`]
   - 说明: 发件人邮箱地址，如果不设置则使用 `capy@capymail.ai`

### 4. 获取必要的凭证

你需要从 Capy 平台获取以下信息：

- `AGENT_WORKER_SECRET`: 这是用于认证 Worker API 的密钥
- `CAPY_USER_EMAIL_ALIAS`: 你的个人邮箱别名（可选）

### 5. 启用 GitHub Actions

1. 进入仓库的 **Actions** 标签页
2. 如果看到提示，点击 **I understand my workflows, go ahead and enable them**
3. 你应该能看到 "Product Hunt Daily Report" workflow

### 6. 测试运行

首次设置后，建议手动触发一次测试：

1. 进入 **Actions** 标签页
2. 点击左侧的 "Product Hunt Daily Report"
3. 点击右侧的 **Run workflow** 按钮
4. 点击绿色的 **Run workflow** 确认

查看运行日志，确认邮件发送成功。

## 运行时间

- **定时执行**: 每天北京时间晚上 9:00 (UTC 13:00)
- **手动触发**: 可以在 GitHub Actions 页面随时手动运行

## 邮件内容

每封邮件包含：

- 日期
- 前10名产品的详细信息：
  - 产品名称
  - 一句话中文总结
  - 分类
  - 评分（1-5星）
  - 是否值得测试的建议
  - Product Hunt 产品链接

## 费用说明

- **GitHub Actions**: 公开仓库完全免费，无限制
- **Capy 邮件服务**: 使用 Capy 平台的邮件服务

## 自定义

### 更改接收邮箱

修改 Secret `RECIPIENT_EMAIL` 的值

### 更改执行时间

编辑 `.github/workflows/daily-report.yml` 文件中的 cron 表达式：

```yaml
schedule:
  - cron: '0 13 * * *'  # UTC 13:00 = 北京时间 21:00
```

Cron 时间对照表：
- 北京时间 09:00 = UTC 01:00 = `'0 1 * * *'`
- 北京时间 12:00 = UTC 04:00 = `'0 4 * * *'`
- 北京时间 21:00 = UTC 13:00 = `'0 13 * * *'`

## 故障排查

### 邮件未收到

1. 检查 GitHub Actions 运行日志
2. 确认所有 Secrets 配置正确
3. 检查邮箱的垃圾邮件文件夹
4. 验证 `RECIPIENT_EMAIL` 配置正确

### Workflow 未自动运行

1. 确保仓库是公开的
2. 检查 Actions 是否已启用
3. GitHub Actions 的定时任务可能有最多 15 分钟的延迟

### API 调用失败

1. 检查 `AGENT_WORKER_BASE_URL` 是否正确
2. 验证 `AGENT_WORKER_SECRET` 是否有效
3. 查看运行日志中的详细错误信息

## 技术栈

- Python 3.11
- GitHub Actions
- Capy Worker API
- Brave Search API (通过 Worker)
- AWS SES (通过 Worker)

## 许可证

MIT License

---

**自动化报告，每日更新，了解最新产品趋势！**
