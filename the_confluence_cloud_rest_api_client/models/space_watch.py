from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.watch_user import WatchUser





T = TypeVar("T", bound="SpaceWatch")



@_attrs_define
class SpaceWatch:
    """ 
        Attributes:
            type_ (str):
            watcher (WatchUser): This essentially the same as the `User` object, but no `_links` property and
                no `_expandable` property (therefore, different required fields).
            space_key (Union[Unset, str]):
            label_name (Union[Unset, str]):
            prefix (Union[Unset, str]):
     """

    type_: str
    watcher: 'WatchUser'
    space_key: Union[Unset, str] = UNSET
    label_name: Union[Unset, str] = UNSET
    prefix: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.watch_user import WatchUser
        type_ = self.type_

        watcher = self.watcher.to_dict()

        space_key = self.space_key

        label_name = self.label_name

        prefix = self.prefix


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "watcher": watcher,
        })
        if space_key is not UNSET:
            field_dict["spaceKey"] = space_key
        if label_name is not UNSET:
            field_dict["labelName"] = label_name
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.watch_user import WatchUser
        d = dict(src_dict)
        type_ = d.pop("type")

        watcher = WatchUser.from_dict(d.pop("watcher"))




        space_key = d.pop("spaceKey", UNSET)

        label_name = d.pop("labelName", UNSET)

        prefix = d.pop("prefix", UNSET)

        space_watch = cls(
            type_=type_,
            watcher=watcher,
            space_key=space_key,
            label_name=label_name,
            prefix=prefix,
        )


        space_watch.additional_properties = d
        return space_watch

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
