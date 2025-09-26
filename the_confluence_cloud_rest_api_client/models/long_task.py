from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.long_task_links import LongTaskLinks





T = TypeVar("T", bound="LongTask")



@_attrs_define
class LongTask:
    """ 
        Attributes:
            id (str): a unique identifier for the long task
            links (LongTaskLinks):
            ari (Union[Unset, str]): the ARI for the long task, based on its ID
     """

    id: str
    links: 'LongTaskLinks'
    ari: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.long_task_links import LongTaskLinks
        id = self.id

        links = self.links.to_dict()

        ari = self.ari


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "links": links,
        })
        if ari is not UNSET:
            field_dict["ari"] = ari

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.long_task_links import LongTaskLinks
        d = dict(src_dict)
        id = d.pop("id")

        links = LongTaskLinks.from_dict(d.pop("links"))




        ari = d.pop("ari", UNSET)

        long_task = cls(
            id=id,
            links=links,
            ari=ari,
        )


        long_task.additional_properties = d
        return long_task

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
