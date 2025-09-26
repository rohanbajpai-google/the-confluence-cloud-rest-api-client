from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import Union
import datetime

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks
  from ..models.user_property_value import UserPropertyValue





T = TypeVar("T", bound="UserProperty")



@_attrs_define
class UserProperty:
    """ 
        Attributes:
            key (str):
            value (UserPropertyValue): The value of the content property.
            id (str): a unique identifier for the user property
            last_modified_date (datetime.datetime): datetime when the property was last modified such as
                `2022-02-01T12:00:00.111Z`
            created_date (datetime.datetime): datetime when the property was created such as `2022-01-01T12:00:00.111Z`
            field_links (Union[Unset, GenericLinks]):
     """

    key: str
    value: 'UserPropertyValue'
    id: str
    last_modified_date: datetime.datetime
    created_date: datetime.datetime
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.user_property_value import UserPropertyValue
        key = self.key

        value = self.value.to_dict()

        id = self.id

        last_modified_date = self.last_modified_date.isoformat()

        created_date = self.created_date.isoformat()

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "value": value,
            "id": id,
            "lastModifiedDate": last_modified_date,
            "createdDate": created_date,
        })
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.user_property_value import UserPropertyValue
        d = dict(src_dict)
        key = d.pop("key")

        value = UserPropertyValue.from_dict(d.pop("value"))




        id = d.pop("id")

        last_modified_date = isoparse(d.pop("lastModifiedDate"))




        created_date = isoparse(d.pop("createdDate"))




        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        user_property = cls(
            key=key,
            value=value,
            id=id,
            last_modified_date=last_modified_date,
            created_date=created_date,
            field_links=field_links,
        )


        user_property.additional_properties = d
        return user_property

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
