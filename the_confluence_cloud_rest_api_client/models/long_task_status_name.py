from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.long_task_status_name_args_item import LongTaskStatusNameArgsItem





T = TypeVar("T", bound="LongTaskStatusName")



@_attrs_define
class LongTaskStatusName:
    """ 
        Attributes:
            key (str):
            args (list['LongTaskStatusNameArgsItem']):
     """

    key: str
    args: list['LongTaskStatusNameArgsItem']
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.long_task_status_name_args_item import LongTaskStatusNameArgsItem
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
        from ..models.long_task_status_name_args_item import LongTaskStatusNameArgsItem
        d = dict(src_dict)
        key = d.pop("key")

        args = []
        _args = d.pop("args")
        for args_item_data in (_args):
            args_item = LongTaskStatusNameArgsItem.from_dict(args_item_data)



            args.append(args_item)


        long_task_status_name = cls(
            key=key,
            args=args,
        )


        long_task_status_name.additional_properties = d
        return long_task_status_name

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
