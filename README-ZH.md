# 项目名称：

------

## 功能简介

- **后端**：基于 Django 的 Web 服务，提供 API 支持。
- **前端**：`llm_agent` 模块负责调用 LLM 模型进行决策（如游戏策略、推理等）。
- **可扩展性**：可在 `llm_agent/models.py` 中灵活更换 LLM 模型（如 Qwen、GPT、DeepSeek 等）。

------

## 使用说明

### 1. 环境准备

确保已安装 Python（建议 3.8+）并创建虚拟环境：

```
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

安装依赖（需有 `requirements.txt` 文件）：

```
pip install -r requirements.txt
```

------

### 2. 启动后端服务

进入项目根目录，运行 Django 开发服务器：

```
cd pve_server
python manage.py runserver
```

访问：http://127.0.0.1:8000

------

### 3. 启动前端智能体（LLM Agent）

在 `llm_agent` 目录下运行：

```
cd pve_serve
python run_douzero.py
```

该脚本将启动一个基于 LLM 的 DouZero 智能体，执行对局或测试任务。

------

### 4. 更换使用的 LLM 模型

你可以在 `llm_agent/models.py` 中修改默认模型配置，例如：

## 结果输出

- 实验结果会保存到：
  - `experiment_results.csv`
  - `v3_results.csv`
- 日志输出到：
  - `llm_agent_log.txt`

------

##  参考文档

- Django 官方文档
- Hugging Face Transformers
- Qwen 模型使用指南

------

## 贡献与反馈

欢迎提交 Issues 或 Pull Requests！
 如有疑问，请联系开发者邮箱：your-email@example.com