from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.archive_pages_body_pages_item import ArchivePagesBodyPagesItem





T = TypeVar("T", bound="ArchivePagesBody")



@_attrs_define
class ArchivePagesBody:
    """ 
        Attributes:
            pages (Union[Unset, list['ArchivePagesBodyPagesItem']]):
     """

    pages: Union[Unset, list['ArchivePagesBodyPagesItem']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.archive_pages_body_pages_item import ArchivePagesBodyPagesItem
        pages: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.pages, Unset):
            pages = []
            for pages_item_data in self.pages:
                pages_item = pages_item_data.to_dict()
                pages.append(pages_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pages is not UNSET:
            field_dict["pages"] = pages

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.archive_pages_body_pages_item import ArchivePagesBodyPagesItem
        d = dict(src_dict)
        pages = []
        _pages = d.pop("pages", UNSET)
        for pages_item_data in (_pages or []):
            pages_item = ArchivePagesBodyPagesItem.from_dict(pages_item_data)



            pages.append(pages_item)


        archive_pages_body = cls(
            pages=pages,
        )


        archive_pages_body.additional_properties = d
        return archive_pages_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
