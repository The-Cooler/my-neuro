from typing import List

from pydantic import BaseModel, Field


class InsertRow(BaseModel):
    """
    Represents a row to be inserted into a Milvus database table.
    """
    id: int = Field(..., description="行的唯一标识。")
    text: str = Field(..., description="行的文本内容。")
    subject: str = Field(..., description="行的主题或分类。")


class MilvusInsert(BaseModel):
    """
    Represents an insert operation for a Milvus collection.
    """
    collection_name: str = Field(..., description="要插入的 Milvus 集合名称。")
    drop_if_exists: bool = Field(False, description="如果集合存在是否删除。")
    texts: List[InsertRow] = Field(..., description="要插入的行列表。")


class MilvusInsertResult(BaseModel):
    """
    Represents the result of an insert operation on a Milvus collection.
    """
    insert_count: int = Field(..., description="成功插入的行数。")
    ids: List[int] = Field(..., description="插入行的ID列表。")


class MilvusQuery(BaseModel):
    """
    Represents a query operation on a Milvus collection.
    """
    collection_name: str = Field(..., description="要查询的 Milvus 集合名称。")
    limit: int = Field(..., description="返回结果的最大数量（top-k）。")
    output_fields: List[str] = Field(..., description="查询结果中包含的字段。")
    query: str = Field(..., description="查询字符串。")


class QueryRow(BaseModel):
    """
    Represents a row returned by a Milvus query.
    """
    id: int = Field(..., description="行的唯一标识。")
    entity: dict = Field(..., description="查询行的实际数据。")
    distance: float = Field(..., description="查询中使用的距离度量。")


class MilvusQueryResult(BaseModel):
    """
    Represents the result of a Milvus query operation.
    """
    result: List[List[QueryRow]] = Field(..., description="包含所有查询结果的嵌套列表。")
