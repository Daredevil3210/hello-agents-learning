import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from hello_agents import HelloAgentsLLM


class MyLLM(HelloAgentsLLM):
    """第七章共用的 LLM 客户端，默认连接 DeepSeek 官方 API。"""

    def __init__(
        self,
        model: Optional[str] = None,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        provider: str = "deepseek",
        **kwargs
    ):
        load_dotenv(Path(__file__).with_name(".env"))
        if provider == "deepseek":
            api_key = (api_key or os.getenv("DEEPSEEK_API_KEY", "")).strip()
            if not api_key:
                raise ValueError("请在系统环境变量或 chapter7/.env 中设置 DEEPSEEK_API_KEY")
            model = model or os.getenv("DEEPSEEK_MODEL", "").strip() or "deepseek-flash"
            base_url = base_url or "https://api.deepseek.com"

        super().__init__(model=model, api_key=api_key, base_url=base_url, provider=provider, **kwargs)
