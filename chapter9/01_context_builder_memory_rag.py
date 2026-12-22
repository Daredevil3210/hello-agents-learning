"""ContextBuilder 结合 MemoryTool 与 RAGTool 的完整示例。"""

from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

from hello_agents.context import ContextBuilder, ContextConfig
from hello_agents.core.message import Message
from hello_agents.tools import MemoryTool, RAGTool


class ContextMemoryTool(MemoryTool):
    """兼容 HelloAgents 0.2.9 中 ContextBuilder 使用的旧版 execute 接口。"""

    def execute(self, action: str, **kwargs):
        return self.run({"action": action, **kwargs})


def main():
    # 1. 初始化工具。使用独立用户、集合及命名空间，便于重复实验。
    memory_tool = ContextMemoryTool(user_id="chapter9-context-demo")
    rag_tool = RAGTool(
        knowledge_base_path="./knowledge_base",
        collection_name="chapter9_rag_knowledge_base",
        rag_namespace="chapter9_context_demo",
    )

    # 2. 创建 ContextBuilder
    config = ContextConfig(
        max_tokens=3000,
        reserve_ratio=0.2,
        min_relevance=0.0,
        enable_compression=True,
    )
    builder = ContextBuilder(
        memory_tool=memory_tool,
        rag_tool=rag_tool,
        config=config,
    )

    # 3. 准备对话历史
    conversation_history = [
        Message(content="我正在开发一个数据分析工具", role="user", timestamp=datetime.now()),
        Message(content="很好!数据分析工具通常需要处理大量数据。您计划使用什么技术栈?", role="assistant", timestamp=datetime.now()),
        Message(content="我打算使用Python和Pandas,已经完成了CSV读取模块", role="user", timestamp=datetime.now()),
        Message(content="不错的选择!Pandas在数据处理方面非常强大。接下来您可能需要考虑数据清洗和转换。", role="assistant", timestamp=datetime.now()),
    ]

    # 4. 添加记忆
    print(memory_tool.run({
        "action": "add",
        "content": "用户正在开发数据分析工具,使用Python和Pandas",
        "memory_type": "semantic",
        "importance": 0.8,
    }))
    print(memory_tool.run({
        "action": "add",
        "content": "已完成CSV读取模块的开发",
        "memory_type": "episodic",
        "importance": 0.7,
    }))

    # 5. 构建上下文
    context = builder.build(
        user_query="如何优化Pandas的内存占用?",
        conversation_history=conversation_history,
        system_instructions=(
            "你是一位资深的Python数据工程顾问。你的回答需要:"
            "1) 提供具体可行的建议 2) 解释技术原理 3) 给出代码示例"
        ),
    )

    print("=" * 80)
    print("构建的上下文:")
    print("=" * 80)
    print(context)
    print("=" * 80)


if __name__ == "__main__":
    main()
