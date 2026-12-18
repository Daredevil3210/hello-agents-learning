from my_llm import MyLLM
from my_simple_agent import MySimpleAgent


if __name__ == "__main__":
    llm = MyLLM()
    agent = MySimpleAgent(name="DeepSeek 助手", llm=llm)
    for _ in agent.stream_run("你好，请用一句话介绍一下你自己。"):
        pass  # 框架会实时打印流式响应
