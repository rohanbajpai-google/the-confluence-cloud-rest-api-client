from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.super_batch_web_resources_expandable import SuperBatchWebResourcesExpandable
  from ..models.super_batch_web_resources_uris import SuperBatchWebResourcesUris
  from ..models.super_batch_web_resources_tags import SuperBatchWebResourcesTags





T = TypeVar("T", bound="SuperBatchWebResources")



@_attrs_define
class SuperBatchWebResources:
    """ 
        Attributes:
            uris (Union[Unset, SuperBatchWebResourcesUris]):
            tags (Union[Unset, SuperBatchWebResourcesTags]):
            metatags (Union[Unset, str]):
            field_expandable (Union[Unset, SuperBatchWebResourcesExpandable]):
     """

    uris: Union[Unset, 'SuperBatchWebResourcesUris'] = UNSET
    tags: Union[Unset, 'SuperBatchWebResourcesTags'] = UNSET
    metatags: Union[Unset, str] = UNSET
    field_expandable: Union[Unset, 'SuperBatchWebResourcesExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.super_batch_web_resources_expandable import SuperBatchWebResourcesExpandable
        from ..models.super_batch_web_resources_uris import SuperBatchWebResourcesUris
        from ..models.super_batch_web_resources_tags import SuperBatchWebResourcesTags
        uris: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.uris, Unset):
            uris = self.uris.to_dict()

        tags: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        metatags = self.metatags

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if uris is not UNSET:
            field_dict["uris"] = uris
        if tags is not UNSET:
            field_dict["tags"] = tags
        if metatags is not UNSET:
            field_dict["metatags"] = metatags
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.super_batch_web_resources_expandable import SuperBatchWebResourcesExpandable
        from ..models.super_batch_web_resources_uris import SuperBatchWebResourcesUris
        from ..models.super_batch_web_resources_tags import SuperBatchWebResourcesTags
        d = dict(src_dict)
        _uris = d.pop("uris", UNSET)
        uris: Union[Unset, SuperBatchWebResourcesUris]
        if isinstance(_uris,  Unset):
            uris = UNSET
        else:
            uris = SuperBatchWebResourcesUris.from_dict(_uris)




        _tags = d.pop("tags", UNSET)
        tags: Union[Unset, SuperBatchWebResourcesTags]
        if isinstance(_tags,  Unset):
            tags = UNSET
        else:
            tags = SuperBatchWebResourcesTags.from_dict(_tags)




        metatags = d.pop("metatags", UNSET)

        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, SuperBatchWebResourcesExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = SuperBatchWebResourcesExpandable.from_dict(_field_expandable)




        super_batch_web_resources = cls(
            uris=uris,
            tags=tags,
            metatags=metatags,
            field_expandable=field_expandable,
        )


        super_batch_web_resources.additional_properties = d
        return super_batch_web_resources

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
