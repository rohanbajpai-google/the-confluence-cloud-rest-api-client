from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.embeddable import Embeddable





T = TypeVar("T", bound="EmbeddedContent")



@_attrs_define
class EmbeddedContent:
    """ 
        Attributes:
            entity_id (Union[Unset, int]):
            entity_type (Union[Unset, str]):
            entity (Union[Unset, Embeddable]):
     """

    entity_id: Union[Unset, int] = UNSET
    entity_type: Union[Unset, str] = UNSET
    entity: Union[Unset, 'Embeddable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.embeddable import Embeddable
        entity_id = self.entity_id

        entity_type = self.entity_type

        entity: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.entity, Unset):
            entity = self.entity.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if entity_id is not UNSET:
            field_dict["entityId"] = entity_id
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type
        if entity is not UNSET:
            field_dict["entity"] = entity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.embeddable import Embeddable
        d = dict(src_dict)
        entity_id = d.pop("entityId", UNSET)

        entity_type = d.pop("entityType", UNSET)

        _entity = d.pop("entity", UNSET)
        entity: Union[Unset, Embeddable]
        if isinstance(_entity,  Unset):
            entity = UNSET
        else:
            entity = Embeddable.from_dict(_entity)




        embedded_content = cls(
            entity_id=entity_id,
            entity_type=entity_type,
            entity=entity,
        )


        embedded_content.additional_properties = d
        return embedded_content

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
