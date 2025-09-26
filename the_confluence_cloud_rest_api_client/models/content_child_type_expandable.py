from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="ContentChildTypeExpandable")



@_attrs_define
class ContentChildTypeExpandable:
    """ 
        Attributes:
            all_ (Union[Unset, str]):
            attachment (Union[Unset, str]):
            comment (Union[Unset, str]):
            page (Union[Unset, str]):
            whiteboard (Union[Unset, str]):
            database (Union[Unset, str]):
            embed (Union[Unset, str]):
            folder (Union[Unset, str]):
     """

    all_: Union[Unset, str] = UNSET
    attachment: Union[Unset, str] = UNSET
    comment: Union[Unset, str] = UNSET
    page: Union[Unset, str] = UNSET
    whiteboard: Union[Unset, str] = UNSET
    database: Union[Unset, str] = UNSET
    embed: Union[Unset, str] = UNSET
    folder: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        all_ = self.all_

        attachment = self.attachment

        comment = self.comment

        page = self.page

        whiteboard = self.whiteboard

        database = self.database

        embed = self.embed

        folder = self.folder


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if all_ is not UNSET:
            field_dict["all"] = all_
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if comment is not UNSET:
            field_dict["comment"] = comment
        if page is not UNSET:
            field_dict["page"] = page
        if whiteboard is not UNSET:
            field_dict["whiteboard"] = whiteboard
        if database is not UNSET:
            field_dict["database"] = database
        if embed is not UNSET:
            field_dict["embed"] = embed
        if folder is not UNSET:
            field_dict["folder"] = folder

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        all_ = d.pop("all", UNSET)

        attachment = d.pop("attachment", UNSET)

        comment = d.pop("comment", UNSET)

        page = d.pop("page", UNSET)

        whiteboard = d.pop("whiteboard", UNSET)

        database = d.pop("database", UNSET)

        embed = d.pop("embed", UNSET)

        folder = d.pop("folder", UNSET)

        content_child_type_expandable = cls(
            all_=all_,
            attachment=attachment,
            comment=comment,
            page=page,
            whiteboard=whiteboard,
            database=database,
            embed=embed,
            folder=folder,
        )


        content_child_type_expandable.additional_properties = d
        return content_child_type_expandable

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
