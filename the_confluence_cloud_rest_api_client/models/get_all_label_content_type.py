from enum import Enum

class GetAllLabelContentType(str, Enum):
    ATTACHMENT = "attachment"
    BLOGPOST = "blogpost"
    PAGE = "page"
    PAGE_TEMPLATE = "page_template"

    def __str__(self) -> str:
        return str(self.value)
