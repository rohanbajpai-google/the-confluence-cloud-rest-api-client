from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.web_resource_dependencies_expandable import WebResourceDependenciesExpandable
  from ..models.web_resource_dependencies_tags import WebResourceDependenciesTags
  from ..models.web_resource_dependencies_uris import WebResourceDependenciesUris
  from ..models.super_batch_web_resources import SuperBatchWebResources





T = TypeVar("T", bound="WebResourceDependencies")



@_attrs_define
class WebResourceDependencies:
    """ 
        Attributes:
            field_expandable (Union[Unset, WebResourceDependenciesExpandable]):
            keys (Union[Unset, list[str]]):
            contexts (Union[Unset, list[str]]):
            uris (Union[Unset, WebResourceDependenciesUris]):
            tags (Union[Unset, WebResourceDependenciesTags]):
            superbatch (Union[Unset, SuperBatchWebResources]):
     """

    field_expandable: Union[Unset, 'WebResourceDependenciesExpandable'] = UNSET
    keys: Union[Unset, list[str]] = UNSET
    contexts: Union[Unset, list[str]] = UNSET
    uris: Union[Unset, 'WebResourceDependenciesUris'] = UNSET
    tags: Union[Unset, 'WebResourceDependenciesTags'] = UNSET
    superbatch: Union[Unset, 'SuperBatchWebResources'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.web_resource_dependencies_expandable import WebResourceDependenciesExpandable
        from ..models.web_resource_dependencies_tags import WebResourceDependenciesTags
        from ..models.web_resource_dependencies_uris import WebResourceDependenciesUris
        from ..models.super_batch_web_resources import SuperBatchWebResources
        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()

        keys: Union[Unset, list[str]] = UNSET
        if not isinstance(self.keys, Unset):
            keys = self.keys



        contexts: Union[Unset, list[str]] = UNSET
        if not isinstance(self.contexts, Unset):
            contexts = self.contexts



        uris: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.uris, Unset):
            uris = self.uris.to_dict()

        tags: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()

        superbatch: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.superbatch, Unset):
            superbatch = self.superbatch.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable
        if keys is not UNSET:
            field_dict["keys"] = keys
        if contexts is not UNSET:
            field_dict["contexts"] = contexts
        if uris is not UNSET:
            field_dict["uris"] = uris
        if tags is not UNSET:
            field_dict["tags"] = tags
        if superbatch is not UNSET:
            field_dict["superbatch"] = superbatch

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.web_resource_dependencies_expandable import WebResourceDependenciesExpandable
        from ..models.web_resource_dependencies_tags import WebResourceDependenciesTags
        from ..models.web_resource_dependencies_uris import WebResourceDependenciesUris
        from ..models.super_batch_web_resources import SuperBatchWebResources
        d = dict(src_dict)
        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, WebResourceDependenciesExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = WebResourceDependenciesExpandable.from_dict(_field_expandable)




        keys = cast(list[str], d.pop("keys", UNSET))


        contexts = cast(list[str], d.pop("contexts", UNSET))


        _uris = d.pop("uris", UNSET)
        uris: Union[Unset, WebResourceDependenciesUris]
        if isinstance(_uris,  Unset):
            uris = UNSET
        else:
            uris = WebResourceDependenciesUris.from_dict(_uris)




        _tags = d.pop("tags", UNSET)
        tags: Union[Unset, WebResourceDependenciesTags]
        if isinstance(_tags,  Unset):
            tags = UNSET
        else:
            tags = WebResourceDependenciesTags.from_dict(_tags)




        _superbatch = d.pop("superbatch", UNSET)
        superbatch: Union[Unset, SuperBatchWebResources]
        if isinstance(_superbatch,  Unset):
            superbatch = UNSET
        else:
            superbatch = SuperBatchWebResources.from_dict(_superbatch)




        web_resource_dependencies = cls(
            field_expandable=field_expandable,
            keys=keys,
            contexts=contexts,
            uris=uris,
            tags=tags,
            superbatch=superbatch,
        )


        web_resource_dependencies.additional_properties = d
        return web_resource_dependencies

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
