from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="AsyncContentBodyExpandable")



@_attrs_define
class AsyncContentBodyExpandable:
    """ 
        Attributes:
            content (Union[Unset, str]):
            embedded_content (Union[Unset, str]):
            webresource (Union[Unset, str]):
            media_token (Union[Unset, str]):
     """

    content: Union[Unset, str] = UNSET
    embedded_content: Union[Unset, str] = UNSET
    webresource: Union[Unset, str] = UNSET
    media_token: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        content = self.content

        embedded_content = self.embedded_content

        webresource = self.webresource

        media_token = self.media_token


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if content is not UNSET:
            field_dict["content"] = content
        if embedded_content is not UNSET:
            field_dict["embeddedContent"] = embedded_content
        if webresource is not UNSET:
            field_dict["webresource"] = webresource
        if media_token is not UNSET:
            field_dict["mediaToken"] = media_token

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content = d.pop("content", UNSET)

        embedded_content = d.pop("embeddedContent", UNSET)

        webresource = d.pop("webresource", UNSET)

        media_token = d.pop("mediaToken", UNSET)

        async_content_body_expandable = cls(
            content=content,
            embedded_content=embedded_content,
            webresource=webresource,
            media_token=media_token,
        )


        async_content_body_expandable.additional_properties = d
        return async_content_body_expandable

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
