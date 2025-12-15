from pydantic import BaseModel, Field, validator
from typing import Optional, List

class OfficeSuppliesInfo(BaseModel):
    office_item: Optional[str]
    quantity: Optional[int] = 1
    project: Optional[str]

    @validator("*", pre=True)
    def empty_to_none(cls, v):
        return None if v == "" else v

    def missing_fields(self) -> List[str]:
        missing = []
        if not self.office_item:
            missing.append("办公物品名称")
        if not self.project:
            missing.append("项目名称")
        return missing
