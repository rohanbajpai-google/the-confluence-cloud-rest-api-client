from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.watch_user import WatchUser





T = TypeVar("T", bound="Watch")



@_attrs_define
class Watch:
    """ 
        Attributes:
            type_ (str):
            watcher (WatchUser): This essentially the same as the `User` object, but no `_links` property and
                no `_expandable` property (therefore, different required fields).
            content_id (int):
     """

    type_: str
    watcher: 'WatchUser'
    content_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.watch_user import WatchUser
        type_ = self.type_

        watcher = self.watcher.to_dict()

        content_id = self.content_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "watcher": watcher,
            "contentId": content_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.watch_user import WatchUser
        d = dict(src_dict)
        type_ = d.pop("type")

        watcher = WatchUser.from_dict(d.pop("watcher"))




        content_id = d.pop("contentId")

        watch = cls(
            type_=type_,
            watcher=watcher,
            content_id=content_id,
        )


        watch.additional_properties = d
        return watch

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
