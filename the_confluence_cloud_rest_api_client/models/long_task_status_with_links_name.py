from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.long_task_status_with_links_name_args_item import LongTaskStatusWithLinksNameArgsItem





T = TypeVar("T", bound="LongTaskStatusWithLinksName")



@_attrs_define
class LongTaskStatusWithLinksName:
    """ 
        Attributes:
            key (str):
            args (list['LongTaskStatusWithLinksNameArgsItem']):
     """

    key: str
    args: list['LongTaskStatusWithLinksNameArgsItem']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.long_task_status_with_links_name_args_item import LongTaskStatusWithLinksNameArgsItem
        key = self.key

        args = []
        for args_item_data in self.args:
            args_item = args_item_data.to_dict()
            args.append(args_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "args": args,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.long_task_status_with_links_name_args_item import LongTaskStatusWithLinksNameArgsItem
        d = dict(src_dict)
        key = d.pop("key")

        args = []
        _args = d.pop("args")
        for args_item_data in (_args):
            args_item = LongTaskStatusWithLinksNameArgsItem.from_dict(args_item_data)



            args.append(args_item)


        long_task_status_with_links_name = cls(
            key=key,
            args=args,
        )


        long_task_status_with_links_name.additional_properties = d
        return long_task_status_with_links_name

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
