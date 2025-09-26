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
  from ..models.icon_type_0 import IconType0
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="Theme")



@_attrs_define
class Theme:
    """ 
        Attributes:
            theme_key (str):
            name (Union[Unset, str]):
            description (Union[Unset, str]):
            icon (Union['IconType0', None, Unset]): This object represents an icon. If used as a profilePicture, this may be
                returned as null, depending on the user's privacy setting.
            field_links (Union[Unset, GenericLinks]):
     """

    theme_key: str
    name: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    icon: Union['IconType0', None, Unset] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.icon_type_0 import IconType0
        from ..models.generic_links import GenericLinks
        theme_key = self.theme_key

        name = self.name

        description = self.description

        icon: Union[None, Unset, dict[str, Any]]
        if isinstance(self.icon, Unset):
            icon = UNSET
        elif isinstance(self.icon, IconType0):
            icon = self.icon.to_dict()
        else:
            icon = self.icon

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "themeKey": theme_key,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.icon_type_0 import IconType0
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        theme_key = d.pop("themeKey")

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        def _parse_icon(data: object) -> Union['IconType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_icon_type_0 = IconType0.from_dict(data)



                return componentsschemas_icon_type_0
            except: # noqa: E722
                pass
            return cast(Union['IconType0', None, Unset], data)

        icon = _parse_icon(d.pop("icon", UNSET))


        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        theme = cls(
            theme_key=theme_key,
            name=name,
            description=description,
            icon=icon,
            field_links=field_links,
        )


        theme.additional_properties = d
        return theme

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
