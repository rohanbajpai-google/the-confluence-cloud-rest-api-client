from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.add_content_restriction_restrictions_user_item_type import AddContentRestrictionRestrictionsUserItemType
from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="AddContentRestrictionRestrictionsUserItem")



@_attrs_define
class AddContentRestrictionRestrictionsUserItem:
    """ A user that the restriction will be applied to. Either the `username`
    or the `userKey` must be specified to identify the user.

        Attributes:
            type_ (AddContentRestrictionRestrictionsUserItemType): Set to 'known'.
            account_id (Union[None, str]): The account ID of the user, which uniquely identifies the user across all
                Atlassian products.
                For example, `384093:32b4d9w0-f6a5-3535-11a3-9c8c88d10192`.
            username (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
            user_key (Union[None, Unset, str]): This property is no longer available and will be removed from the
                documentation soon.
                Use `accountId` instead.
                See the [deprecation notice](/cloud/confluence/deprecation-notice-user-privacy-api-migration-guide/) for
                details.
     """

    type_: AddContentRestrictionRestrictionsUserItemType
    account_id: Union[None, str]
    username: Union[None, Unset, str] = UNSET
    user_key: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        account_id: Union[None, str]
        account_id = self.account_id

        username: Union[None, Unset, str]
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        user_key: Union[None, Unset, str]
        if isinstance(self.user_key, Unset):
            user_key = UNSET
        else:
            user_key = self.user_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "accountId": account_id,
        })
        if username is not UNSET:
            field_dict["username"] = username
        if user_key is not UNSET:
            field_dict["userKey"] = user_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = AddContentRestrictionRestrictionsUserItemType(d.pop("type"))




        def _parse_account_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_id = _parse_account_id(d.pop("accountId"))


        def _parse_username(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        username = _parse_username(d.pop("username", UNSET))


        def _parse_user_key(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        user_key = _parse_user_key(d.pop("userKey", UNSET))


        add_content_restriction_restrictions_user_item = cls(
            type_=type_,
            account_id=account_id,
            username=username,
            user_key=user_key,
        )


        add_content_restriction_restrictions_user_item.additional_properties = d
        return add_content_restriction_restrictions_user_item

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
