from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks
  from ..models.macro_instance_parameters import MacroInstanceParameters





T = TypeVar("T", bound="MacroInstance")



@_attrs_define
class MacroInstance:
    """ 
        Attributes:
            name (Union[Unset, str]):
            body (Union[Unset, str]):
            parameters (Union[Unset, MacroInstanceParameters]):
            field_links (Union[Unset, GenericLinks]):
     """

    name: Union[Unset, str] = UNSET
    body: Union[Unset, str] = UNSET
    parameters: Union[Unset, 'MacroInstanceParameters'] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        from ..models.macro_instance_parameters import MacroInstanceParameters
        name = self.name

        body = self.body

        parameters: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if body is not UNSET:
            field_dict["body"] = body
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        from ..models.macro_instance_parameters import MacroInstanceParameters
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        body = d.pop("body", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: Union[Unset, MacroInstanceParameters]
        if isinstance(_parameters,  Unset):
            parameters = UNSET
        else:
            parameters = MacroInstanceParameters.from_dict(_parameters)




        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        macro_instance = cls(
            name=name,
            body=body,
            parameters=parameters,
            field_links=field_links,
        )


        macro_instance.additional_properties = d
        return macro_instance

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
