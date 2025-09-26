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
  from ..models.content_property_expandable import ContentPropertyExpandable
  from ..models.generic_links import GenericLinks
  from ..models.content_property_value_type_2 import ContentPropertyValueType2
  from ..models.content_property_version import ContentPropertyVersion





T = TypeVar("T", bound="ContentProperty")



@_attrs_define
class ContentProperty:
    """ 
        Attributes:
            id (str):
            key (str):
            value (Union['ContentPropertyValueType2', bool, list[str], str]): The value of the content property. This can be
                empty or a complex object.
            field_links (GenericLinks):
            version (Union[Unset, ContentPropertyVersion]):
            field_expandable (Union[Unset, ContentPropertyExpandable]):
     """

    id: str
    key: str
    value: Union['ContentPropertyValueType2', bool, list[str], str]
    field_links: 'GenericLinks'
    version: Union[Unset, 'ContentPropertyVersion'] = UNSET
    field_expandable: Union[Unset, 'ContentPropertyExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_property_expandable import ContentPropertyExpandable
        from ..models.generic_links import GenericLinks
        from ..models.content_property_value_type_2 import ContentPropertyValueType2
        from ..models.content_property_version import ContentPropertyVersion
        id = self.id

        key = self.key

        value: Union[bool, dict[str, Any], list[str], str]
        if isinstance(self.value, list):
            value = self.value


        elif isinstance(self.value, ContentPropertyValueType2):
            value = self.value.to_dict()
        else:
            value = self.value

        field_links = self.field_links.to_dict()

        version: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.version, Unset):
            version = self.version.to_dict()

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "key": key,
            "value": value,
            "_links": field_links,
        })
        if version is not UNSET:
            field_dict["version"] = version
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_property_expandable import ContentPropertyExpandable
        from ..models.generic_links import GenericLinks
        from ..models.content_property_value_type_2 import ContentPropertyValueType2
        from ..models.content_property_version import ContentPropertyVersion
        d = dict(src_dict)
        id = d.pop("id")

        key = d.pop("key")

        def _parse_value(data: object) -> Union['ContentPropertyValueType2', bool, list[str], str]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                value_type_0 = cast(list[str], data)

                return value_type_0
            except: # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                value_type_2 = ContentPropertyValueType2.from_dict(data)



                return value_type_2
            except: # noqa: E722
                pass
            return cast(Union['ContentPropertyValueType2', bool, list[str], str], data)

        value = _parse_value(d.pop("value"))


        field_links = GenericLinks.from_dict(d.pop("_links"))




        _version = d.pop("version", UNSET)
        version: Union[Unset, ContentPropertyVersion]
        if isinstance(_version,  Unset):
            version = UNSET
        else:
            version = ContentPropertyVersion.from_dict(_version)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, ContentPropertyExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = ContentPropertyExpandable.from_dict(_field_expandable)




        content_property = cls(
            id=id,
            key=key,
            value=value,
            field_links=field_links,
            version=version,
            field_expandable=field_expandable,
        )


        content_property.additional_properties = d
        return content_property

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
