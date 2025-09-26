from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import Union






T = TypeVar("T", bound="UserDetailsBusiness")



@_attrs_define
class UserDetailsBusiness:
    """ 
        Attributes:
            position (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no replacement.
                See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
            department (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no
                replacement. See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
            location (Union[Unset, str]): This property has been deprecated due to privacy changes. There is no replacement.
                See the
                [migration guide](https://developer.atlassian.com/cloud/confluence/deprecation-notice-user-privacy-api-
                migration-guide/)
                for details.
     """

    position: Union[Unset, str] = UNSET
    department: Union[Unset, str] = UNSET
    location: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        position = self.position

        department = self.department

        location = self.location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if position is not UNSET:
            field_dict["position"] = position
        if department is not UNSET:
            field_dict["department"] = department
        if location is not UNSET:
            field_dict["location"] = location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        position = d.pop("position", UNSET)

        department = d.pop("department", UNSET)

        location = d.pop("location", UNSET)

        user_details_business = cls(
            position=position,
            department=department,
            location=location,
        )


        user_details_business.additional_properties = d
        return user_details_business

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
