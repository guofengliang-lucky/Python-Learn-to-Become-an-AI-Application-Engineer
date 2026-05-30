"""
⚙️ Phase 0 — 基础配置

学习点:
  - pydantic-settings 自动从环境变量加载配置
  - 类型注解让配置有自动补全和校验
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AI Engineer"
    debug: bool = False

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
