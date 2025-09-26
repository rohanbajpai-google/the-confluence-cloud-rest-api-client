from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="UserDetailsPersonal")



@_attrs_define
class UserDetailsPersonal:
    """ 
        Attributes:
            phone (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no replacement.
                See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
            im (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no replacement. See
                the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
            website (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no replacement.
                See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
            email (Union[Unset, str]): This property has been deprecated due to privacy changes. Use the `User.email`
                property instead. See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
     """

    phone: Union[Unset, str] = UNSET
    im: Union[Unset, str] = UNSET
    website: Union[Unset, str] = UNSET
    email: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        phone = self.phone

        im = self.im

        website = self.website

        email = self.email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if phone is not UNSET:
            field_dict["phone"] = phone
        if im is not UNSET:
            field_dict["im"] = im
        if website is not UNSET:
            field_dict["website"] = website
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        phone = d.pop("phone", UNSET)

        im = d.pop("im", UNSET)

        website = d.pop("website", UNSET)

        email = d.pop("email", UNSET)

        user_details_personal = cls(
            phone=phone,
            im=im,
            website=website,
            email=email,
        )


        user_details_personal.additional_properties = d
        return user_details_personal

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
