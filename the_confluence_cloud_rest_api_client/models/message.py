from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.message_args_item_type_1 import MessageArgsItemType1





T = TypeVar("T", bound="Message")



@_attrs_define
class Message:
    """ 
        Attributes:
            args (list[Union['MessageArgsItemType1', str]]):
            translation (Union[Unset, str]):
     """

    args: list[Union['MessageArgsItemType1', str]]
    translation: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.message_args_item_type_1 import MessageArgsItemType1
        args = []
        for args_item_data in self.args:
            args_item: Union[dict[str, Any], str]
            if isinstance(args_item_data, MessageArgsItemType1):
                args_item = args_item_data.to_dict()
            else:
                args_item = args_item_data
            args.append(args_item)



        translation = self.translation


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "args": args,
        })
        if translation is not UNSET:
            field_dict["translation"] = translation

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.message_args_item_type_1 import MessageArgsItemType1
        d = dict(src_dict)
        args = []
        _args = d.pop("args")
        for args_item_data in (_args):
            def _parse_args_item(data: object) -> Union['MessageArgsItemType1', str]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    args_item_type_1 = MessageArgsItemType1.from_dict(data)



                    return args_item_type_1
                except: # noqa: E722
                    pass
                return cast(Union['MessageArgsItemType1', str], data)

            args_item = _parse_args_item(args_item_data)

            args.append(args_item)


        translation = d.pop("translation", UNSET)

        message = cls(
            args=args,
            translation=translation,
        )


        message.additional_properties = d
        return message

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
