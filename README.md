# Hello Agents 学习记录

记录我目前在 Hello Agents 第 1–4 章的学习进度。仓库包含课程示例、本地练习和实验脚本。

- 第 1 章：初识智能体，练习天气查询、工具调用和第一个智能体。
- 第 2 章：ELIZA 规则匹配示例。
- 第 3 章：Bigram、BPE、词嵌入、Transformer 和 Qwen3 采样实验。
- 第 4 章（当前进度）：大模型客户端与流式输出、SerpApi 网页搜索、工具注册与执行，以及 ReAct 的 Thought、Action 和 Observation 循环。目录也保留了 Plan-and-Solve 和 Reflection 示例。

## 第 4 章学习索引

- [llm_client.py](chapter4/llm_client.py) 从环境变量读取模型配置，逐块接收并拼接模型回答。
- [tools.py](chapter4/tools.py) 用 SerpApi 搜索网页，提取答案或结果摘要，并通过 `ToolExecutor` 按名称注册和查找工具。
- [ReAct.py](chapter4/ReAct.py) 解析模型输出中的 `Thought` 和 `Action`，执行工具并把结果作为 `Observation` 写入历史，收到 `Finish[...]` 后返回答案。

学习快照见 [GitHub Releases](https://github.com/Daredevil3210/hello-agents-learning/releases)。

部分脚本需要各自的依赖与服务配置。调用大模型或搜索服务前，请在本机配置对应的环境变量，例如 `LLM_API_KEY`、`LLM_MODEL_ID`、`LLM_BASE_URL`、`TAVILY_API_KEY` 或 `SERPAPI_API_KEY`。

## 来源和许可

课程代码来自 [Datawhale《Hello Agents》](https://github.com/datawhalechina/hello-agents/tree/main/code)。此仓库保留了课程示例和本地学习改动。发布副本将脚本中的硬编码凭据改为读取环境变量，并清除了 Notebook 的执行输出。

课程内容沿用上游 CC BY-NC-SA 4.0 许可，详见 [LICENSE.txt](LICENSE.txt)。
