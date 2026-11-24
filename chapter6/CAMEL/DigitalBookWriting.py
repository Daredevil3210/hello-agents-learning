import os

from camel.models import ModelFactory
from camel.societies import RolePlaying
from camel.types import ModelPlatformType
from camel.utils import print_text_animated
from colorama import Fore
from dotenv import load_dotenv

# 定义协作任务
TASK_PROMPT = """
创作一本关于"拖延症心理学"的短篇电子书，目标读者是对心理学感兴趣的普通大众。
要求：
1. 内容科学严谨，基于实证研究
2. 语言通俗易懂，避免过多专业术语
3. 包含实用的改善建议和案例分析
4. 篇幅控制在8000-10000字
5. 结构清晰，包含引言、核心章节和总结
"""


def main(chat_turn_limit: int = 30) -> None:
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("请设置 DEEPSEEK_API_KEY 环境变量，或将其填入本目录的 .env 文件")

    model = ModelFactory.create(
        model_platform=ModelPlatformType.DEEPSEEK,
        model_type=os.getenv("DEEPSEEK_MODEL", "").strip() or "deepseek-flash",
        url="https://api.deepseek.com",
        api_key=api_key,
        model_config_dict={"reasoning_effort": "none"},
    )

    print(Fore.YELLOW + f"协作任务:\n{TASK_PROMPT}\n")
    role_play_session = RolePlaying(
        assistant_role_name="心理学家",
        user_role_name="作家",
        task_prompt=TASK_PROMPT,
        model=model,
    )
    print(Fore.CYAN + f"具体任务描述:\n{role_play_session.task_prompt}\n")

    input_msg = role_play_session.init_chat()
    completed_turns = 0
    for _ in range(chat_turn_limit):
        assistant_response, user_response = role_play_session.step(input_msg)
        assistant_msg, user_msg = assistant_response.msg, user_response.msg
        if assistant_msg is None or user_msg is None:
            break

        completed_turns += 1
        print_text_animated(Fore.BLUE + f"作家:\n\n{user_msg.content}\n")
        print_text_animated(Fore.GREEN + f"心理学家:\n\n{assistant_msg.content}\n")

        if "CAMEL_TASK_DONE" in user_msg.content:
            print(Fore.MAGENTA + "✅ 电子书创作完成！")
            break

        input_msg = assistant_msg

    print(Fore.YELLOW + f"总共进行了 {completed_turns} 轮协作对话")


if __name__ == "__main__":
    main()
