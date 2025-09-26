from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.user_details_personal import UserDetailsPersonal
  from ..models.user_details_business import UserDetailsBusiness





T = TypeVar("T", bound="UserDetails")



@_attrs_define
class UserDetails:
    """ 
        Attributes:
            business (Union[Unset, UserDetailsBusiness]):
            personal (Union[Unset, UserDetailsPersonal]):
     """

    business: Union[Unset, 'UserDetailsBusiness'] = UNSET
    personal: Union[Unset, 'UserDetailsPersonal'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.user_details_personal import UserDetailsPersonal
        from ..models.user_details_business import UserDetailsBusiness
        business: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.business, Unset):
            business = self.business.to_dict()

        personal: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.personal, Unset):
            personal = self.personal.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if business is not UNSET:
            field_dict["business"] = business
        if personal is not UNSET:
            field_dict["personal"] = personal

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_details_personal import UserDetailsPersonal
        from ..models.user_details_business import UserDetailsBusiness
        d = dict(src_dict)
        _business = d.pop("business", UNSET)
        business: Union[Unset, UserDetailsBusiness]
        if isinstance(_business,  Unset):
            business = UNSET
        else:
            business = UserDetailsBusiness.from_dict(_business)




        _personal = d.pop("personal", UNSET)
        personal: Union[Unset, UserDetailsPersonal]
        if isinstance(_personal,  Unset):
            personal = UNSET
        else:
            personal = UserDetailsPersonal.from_dict(_personal)




        user_details = cls(
            business=business,
            personal=personal,
        )


        user_details.additional_properties = d
        return user_details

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
