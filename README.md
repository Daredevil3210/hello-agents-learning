# Hello Agents 学习记录

记录我目前在 Hello Agents 第 1–4 章的学习进度。仓库包含课程示例、本地练习和实验脚本。

- 第 1 章：初识智能体，练习天气查询、工具调用和第一个智能体。
- 第 2 章：ELIZA 规则匹配示例。
- 第 3 章：Bigram、BPE、词嵌入、Transformer 和 Qwen3 采样实验。
- 第 4 章：大模型客户端、流式输出及 ReAct、Plan-and-Solve 和 Reflection 示例。

部分脚本需要各自的依赖与服务配置。调用大模型或搜索服务前，请在本机配置对应的环境变量，例如 `LLM_API_KEY`、`LLM_MODEL_ID`、`LLM_BASE_URL`、`TAVILY_API_KEY` 或 `SERPAPI_API_KEY`。

## 来源和许可

课程代码来自 [Datawhale《Hello Agents》](https://github.com/datawhalechina/hello-agents/tree/main/code)。此仓库保留了课程示例和本地学习改动。发布副本将脚本中的硬编码凭据改为读取环境变量，并清除了 Notebook 的执行输出。

课程内容沿用上游 CC BY-NC-SA 4.0 许可，详见 [LICENSE.txt](LICENSE.txt)。
