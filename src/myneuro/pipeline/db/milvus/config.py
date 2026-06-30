from pydantic import BaseModel, Field

from myneuro.pipeline.db.milvus.milvus_sync import MilvusDatabaseConfig


#########
# VecDB #
#########

class VectorDBConfig(BaseModel):
    enable: bool = Field(default=True, description="是否启用向量数据库。")
    milvus: MilvusDatabaseConfig = Field(default=MilvusDatabaseConfig(),
                                         description="Milvus 数据库配置。")
