import httpx
from app.config import get_settings

class MindIEClient:
    def __init__(self):
        s = get_settings()
        self.base = s.mindie_base_url.rstrip("/")
        self.mock = s.mock_mindie

    async def ready(self) -> bool:
        if self.mock:
            return True
        # MindIE 无固定“/health”，用 /generate 做轻探活（空输入或短输入）
        url = f"{self.base}/generate"
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                r = await client.post(url, json={"inputs": "ping", "stream": False})
                return r.status_code == 200
        except Exception:
            return False

    async def generate(self, prompt: str) -> str:
        if self.mock:
            return f"[MOCK@MindIE] {prompt}"
        url = f"{self.base}/generate"
        payload = {"inputs": prompt, "stream": False}
        async with httpx.AsyncClient(timeout=120) as client:
            r = await client.post(url, json=payload)
            r.raise_for_status()
            data = r.json()
            # 文档示例返回 {"generated_text": "..."}；不同版本返回结构可能包含列表，做下兼容
            if isinstance(data, dict) and "generated_text" in data:
                return data["generated_text"]
            if isinstance(data, list) and data and "generated_text" in data[0]:
                return data[0]["generated_text"]
            # 兜底
            return str(data)

