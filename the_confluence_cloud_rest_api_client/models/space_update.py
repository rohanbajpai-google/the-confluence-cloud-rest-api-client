from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.space_update_homepage_type_0 import SpaceUpdateHomepageType0
  from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0





T = TypeVar("T", bound="SpaceUpdate")



@_attrs_define
class SpaceUpdate:
    """ The properties of a space that can be updated.

        Attributes:
            name (Union[None, Unset, str]): The updated name of the space.
            description (Union['SpaceDescriptionCreateType0', None, Unset]): The description of the new/updated space. Note,
                only the 'plain' representation
                can be used for the description when creating or updating a space.
            homepage (Union['SpaceUpdateHomepageType0', None, Unset]): The updated homepage for this space
            type_ (Union[Unset, str]): The updated type for this space.
            status (Union[None, Unset, str]): The updated status for this space.
     """

    name: Union[None, Unset, str] = UNSET
    description: Union['SpaceDescriptionCreateType0', None, Unset] = UNSET
    homepage: Union['SpaceUpdateHomepageType0', None, Unset] = UNSET
    type_: Union[Unset, str] = UNSET
    status: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.space_update_homepage_type_0 import SpaceUpdateHomepageType0
        from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0
        name: Union[None, Unset, str]
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: Union[None, Unset, dict[str, Any]]
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, SpaceDescriptionCreateType0):
            description = self.description.to_dict()
        else:
            description = self.description

        homepage: Union[None, Unset, dict[str, Any]]
        if isinstance(self.homepage, Unset):
            homepage = UNSET
        elif isinstance(self.homepage, SpaceUpdateHomepageType0):
            homepage = self.homepage.to_dict()
        else:
            homepage = self.homepage

        type_ = self.type_

        status: Union[None, Unset, str]
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.space_update_homepage_type_0 import SpaceUpdateHomepageType0
        from ..models.space_description_create_type_0 import SpaceDescriptionCreateType0
        d = dict(src_dict)
        def _parse_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_description(data: object) -> Union['SpaceDescriptionCreateType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_space_description_create_type_0 = SpaceDescriptionCreateType0.from_dict(data)



                return componentsschemas_space_description_create_type_0
            except: # noqa: E722
                pass
            return cast(Union['SpaceDescriptionCreateType0', None, Unset], data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_homepage(data: object) -> Union['SpaceUpdateHomepageType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                homepage_type_0 = SpaceUpdateHomepageType0.from_dict(data)



                return homepage_type_0
            except: # noqa: E722
                pass
            return cast(Union['SpaceUpdateHomepageType0', None, Unset], data)

        homepage = _parse_homepage(d.pop("homepage", UNSET))


        type_ = d.pop("type", UNSET)

        def _parse_status(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        status = _parse_status(d.pop("status", UNSET))


        space_update = cls(
            name=name,
            description=description,
            homepage=homepage,
            type_=type_,
            status=status,
        )


        space_update.additional_properties = d
        return space_update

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
