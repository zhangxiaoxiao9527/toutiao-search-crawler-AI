# toutiao-search-crawler-AI

基于 Python 的今日头条搜索爬虫与 AI 摘要项目。项目会先使用 Playwright 抓取今日头条搜索结果中的文章数据，再通过 OpenAI 兼容接口调用大模型生成中文摘要，并将最终结果输出到控制台。

## 运行示例
![示例](./img/1.png)

## 功能特性

- 使用关键词抓取今日头条搜索结果
- 自动进入文章详情页提取标题、正文、发布时间、作者、点赞数和链接
- 支持并发抓取文章详情页
- 使用 OpenAI Python SDK 接入 OpenAI 兼容大模型服务
- 支持通过环境变量替换 `BASE_URL`、`API_KEY` 和模型名称
- 将多篇文章内容汇总为结构化中文摘要
- 使用 `requirements.txt` 管理依赖，适合轻量脚本和快速部署

## 技术栈

- Python 3.10+
- Playwright
- OpenAI Python SDK
- OpenAI-compatible LLM API
- python-dotenv

## 项目结构

```text
.
├── main.py                     # 程序入口：抓取数据并调用大模型总结
├── summarizer.py               # OpenAI 兼容大模型接口调用逻辑
├── requirements.txt            # Python 依赖列表
├── .env.example                # 环境变量示例
└── toutiao_search_crawler/
    ├── __init__.py
    └── crawler.py              # 今日头条搜索爬虫核心逻辑
```

## 处理流程

```text
输入搜索关键词
      ↓
打开今日头条搜索页
      ↓
收集文章详情页链接
      ↓
并发抓取文章正文和元数据
      ↓
调用 OpenAI 兼容大模型总结文章内容
      ↓
在控制台打印摘要结果
```

## 安装

在 Windows PowerShell 中执行：

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m playwright install chromium
```

如果你已经创建过虚拟环境，只需要安装依赖和 Chromium：

```powershell
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m playwright install chromium
```

## 配置

复制环境变量模板：

```powershell
Copy-Item .env.example .env
```

然后在 `.env` 中填写 OpenAI 兼容大模型服务配置：

```text
LLM_API_KEY=your_openai_compatible_api_key
LLM_BASE_URL=https://api.minimaxi.com/v1
LLM_MODEL=MiniMax-M2.7
```

`LLM_BASE_URL`、`LLM_API_KEY` 和 `LLM_MODEL` 都是通用配置。只要目标服务兼容 OpenAI Chat Completions API，就可以替换为其他服务商的接口地址、密钥和模型名称。

可选爬虫配置：

```text
TOUTIAO_SEARCH_KEYWORD=人工智能 最新进展
TOUTIAO_LIMIT=5
TOUTIAO_CONCURRENCY=4
TOUTIAO_DELAY_SECONDS=0.8
```

## 运行

使用默认配置运行：

```powershell
.\.venv\Scripts\python main.py
```

指定搜索关键词和抓取数量：

```powershell
.\.venv\Scripts\python main.py --keyword "人工智能 最新进展" --limit 5
```

调试时显示浏览器窗口：

```powershell
.\.venv\Scripts\python main.py --keyword "人工智能 最新进展" --limit 3 --headed
```

## 命令行参数

| 参数 | 说明 | 默认值 |
| --- | --- | --- |
| `--keyword` | 今日头条搜索关键词 | `.env` 中的 `TOUTIAO_SEARCH_KEYWORD`，未配置时使用内置默认值 |
| `--limit` | 最多抓取的文章数量 | `5` |
| `--concurrency` | 文章详情页并发抓取数量 | `4` |
| `--delay` | 单篇文章抓取完成后的等待秒数 | `0.8` |
| `--headed` | 显示浏览器窗口，便于调试 | 默认关闭 |

## 输出示例

程序会在抓取完成后输出大模型生成的摘要：

```text
===== 大模型总结结果 =====

1. 总览
...

2. 要点列表
...

3. 值得继续关注的问题
...
```

## 常见问题

### 1. 提示缺少 `LLM_API_KEY`

请确认已经创建 `.env` 文件，并填写：

```text
LLM_API_KEY=your_openai_compatible_api_key
```

注意：`.env.example` 只是模板文件，程序运行时默认读取 `.env`。

### 2. 出现 `openai.APIConnectionError`

通常是当前网络无法连接大模型接口。请检查：

- `LLM_BASE_URL` 是否正确
- 当前网络是否可以访问该接口地址
- 是否需要配置代理
- API Key 所属服务商或区域是否与接口地址匹配

### 3. 大模型接口返回 HTTP 错误

请根据错误信息检查：

- `LLM_API_KEY` 是否有效
- `LLM_MODEL` 是否为当前服务商支持的模型名称
- 当前账号是否有该模型的调用权限
- 请求内容是否超过模型上下文长度限制

### 4. Playwright 提示找不到浏览器

请安装 Chromium：

```powershell
.\.venv\Scripts\python -m playwright install chromium
```

### 5. 没有抓取到文章

可能原因包括：

- 今日头条页面结构变化
- 搜索结果为空
- 页面触发风控或需要人工验证
- 网络加载较慢

可以尝试使用 `--headed` 查看浏览器中的实际页面状态。

## 合规说明

本项目仅用于学习、研究和技术验证。使用时请遵守目标网站的服务条款、robots 协议、访问频率限制以及相关法律法规。请勿将本项目用于未授权的数据采集、商业抓取或其他违规用途。

## License

MIT License
