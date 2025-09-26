from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union






T = TypeVar("T", bound="AsyncContentBodyMediaToken")



@_attrs_define
class AsyncContentBodyMediaToken:
    """ 
        Attributes:
            collection_ids (Union[Unset, list[str]]):
            content_id (Union[Unset, str]):
            expiry_date_time (Union[Unset, str]):
            file_ids (Union[Unset, list[str]]):
            token (Union[Unset, str]):
     """

    collection_ids: Union[Unset, list[str]] = UNSET
    content_id: Union[Unset, str] = UNSET
    expiry_date_time: Union[Unset, str] = UNSET
    file_ids: Union[Unset, list[str]] = UNSET
    token: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        collection_ids: Union[Unset, list[str]] = UNSET
        if not isinstance(self.collection_ids, Unset):
            collection_ids = self.collection_ids



        content_id = self.content_id

        expiry_date_time = self.expiry_date_time

        file_ids: Union[Unset, list[str]] = UNSET
        if not isinstance(self.file_ids, Unset):
            file_ids = self.file_ids



        token = self.token


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if collection_ids is not UNSET:
            field_dict["collectionIds"] = collection_ids
        if content_id is not UNSET:
            field_dict["contentId"] = content_id
        if expiry_date_time is not UNSET:
            field_dict["expiryDateTime"] = expiry_date_time
        if file_ids is not UNSET:
            field_dict["fileIds"] = file_ids
        if token is not UNSET:
            field_dict["token"] = token

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        collection_ids = cast(list[str], d.pop("collectionIds", UNSET))


        content_id = d.pop("contentId", UNSET)

        expiry_date_time = d.pop("expiryDateTime", UNSET)

        file_ids = cast(list[str], d.pop("fileIds", UNSET))


        token = d.pop("token", UNSET)

        async_content_body_media_token = cls(
            collection_ids=collection_ids,
            content_id=content_id,
            expiry_date_time=expiry_date_time,
            file_ids=file_ids,
            token=token,
        )


        async_content_body_media_token.additional_properties = d
        return async_content_body_media_token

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
