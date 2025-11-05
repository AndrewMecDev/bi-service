from pydantic import BaseModel, Field
import os

class Settings(BaseModel):
    db_host: str = Field(default_factory=lambda: os.getenv("DB_HOST", "mysql"))
    db_port: int = Field(default_factory=lambda: int(os.getenv("DB_PORT", "3306")))
    db_name: str = Field(default_factory=lambda: os.getenv("DB_NAME", "banking"))
    db_user: str = Field(default_factory=lambda: os.getenv("DB_USER", "root"))
    db_password: str = Field(default_factory=lambda: os.getenv("DB_PASSWORD", "root"))

    port: int = Field(default_factory=lambda: int(os.getenv("PORT", "8084")))
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    db_query_timeout: int = Field(default_factory=lambda: int(os.getenv("DB_QUERY_TIMEOUT", "30")))

    @property
    def sqlalchemy_url(self) -> str:
        return (
            f"mysql+pymysql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

settings = Settings()