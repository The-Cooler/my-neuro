from pydantic import BaseModel, Field


class ResourceServerConfig(BaseModel):
    host: str = Field("0.0.0.0", description="资源服务器的主机地址")
    port: int = Field(8899, description="资源服务器的端口号")