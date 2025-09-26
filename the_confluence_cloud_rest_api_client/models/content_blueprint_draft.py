from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.content_blueprint_draft_status import ContentBlueprintDraftStatus
from ..models.content_blueprint_draft_type import ContentBlueprintDraftType
from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.content_blueprint_draft_ancestors_type_0_item import ContentBlueprintDraftAncestorsType0Item
  from ..models.content_blueprint_draft_version import ContentBlueprintDraftVersion
  from ..models.content_blueprint_draft_space import ContentBlueprintDraftSpace





T = TypeVar("T", bound="ContentBlueprintDraft")



@_attrs_define
class ContentBlueprintDraft:
    """ 
        Attributes:
            version (ContentBlueprintDraftVersion): The version for the new content.
            title (str): The title of the content. If you don't want to change the title,
                set this to the current title of the draft.
            type_ (ContentBlueprintDraftType): The type of content. Set this to `page`.
            status (Union[Unset, ContentBlueprintDraftStatus]): The status of the content. Set this to `current` or omit it
                altogether. Default: ContentBlueprintDraftStatus.CURRENT.
            space (Union[Unset, ContentBlueprintDraftSpace]): The space for the content.
            ancestors (Union[None, Unset, list['ContentBlueprintDraftAncestorsType0Item']]): The new ancestor (i.e. parent
                page) for the content. If you have
                specified an ancestor, you must also specify a `space` property
                in the request body for the space that the ancestor is in.

                Note, if you specify more than one ancestor, the last ID in the array
                will be selected as the parent page for the content.
     """

    version: 'ContentBlueprintDraftVersion'
    title: str
    type_: ContentBlueprintDraftType
    status: Union[Unset, ContentBlueprintDraftStatus] = ContentBlueprintDraftStatus.CURRENT
    space: Union[Unset, 'ContentBlueprintDraftSpace'] = UNSET
    ancestors: Union[None, Unset, list['ContentBlueprintDraftAncestorsType0Item']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_blueprint_draft_ancestors_type_0_item import ContentBlueprintDraftAncestorsType0Item
        from ..models.content_blueprint_draft_version import ContentBlueprintDraftVersion
        from ..models.content_blueprint_draft_space import ContentBlueprintDraftSpace
        version = self.version.to_dict()

        title = self.title

        type_ = self.type_.value

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        space: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.space, Unset):
            space = self.space.to_dict()

        ancestors: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.ancestors, Unset):
            ancestors = UNSET
        elif isinstance(self.ancestors, list):
            ancestors = []
            for ancestors_type_0_item_data in self.ancestors:
                ancestors_type_0_item = ancestors_type_0_item_data.to_dict()
                ancestors.append(ancestors_type_0_item)


        else:
            ancestors = self.ancestors


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "title": title,
            "type": type_,
        })
        if status is not UNSET:
            field_dict["status"] = status
        if space is not UNSET:
            field_dict["space"] = space
        if ancestors is not UNSET:
            field_dict["ancestors"] = ancestors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_blueprint_draft_ancestors_type_0_item import ContentBlueprintDraftAncestorsType0Item
        from ..models.content_blueprint_draft_version import ContentBlueprintDraftVersion
        from ..models.content_blueprint_draft_space import ContentBlueprintDraftSpace
        d = dict(src_dict)
        version = ContentBlueprintDraftVersion.from_dict(d.pop("version"))




        title = d.pop("title")

        type_ = ContentBlueprintDraftType(d.pop("type"))




        _status = d.pop("status", UNSET)
        status: Union[Unset, ContentBlueprintDraftStatus]
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = ContentBlueprintDraftStatus(_status)




        _space = d.pop("space", UNSET)
        space: Union[Unset, ContentBlueprintDraftSpace]
        if isinstance(_space,  Unset):
            space = UNSET
        else:
            space = ContentBlueprintDraftSpace.from_dict(_space)




        def _parse_ancestors(data: object) -> Union[None, Unset, list['ContentBlueprintDraftAncestorsType0Item']]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ancestors_type_0 = []
                _ancestors_type_0 = data
                for ancestors_type_0_item_data in (_ancestors_type_0):
                    ancestors_type_0_item = ContentBlueprintDraftAncestorsType0Item.from_dict(ancestors_type_0_item_data)



                    ancestors_type_0.append(ancestors_type_0_item)

                return ancestors_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, list['ContentBlueprintDraftAncestorsType0Item']], data)

        ancestors = _parse_ancestors(d.pop("ancestors", UNSET))


        content_blueprint_draft = cls(
            version=version,
            title=title,
            type_=type_,
            status=status,
            space=space,
            ancestors=ancestors,
        )


        content_blueprint_draft.additional_properties = d
        return content_blueprint_draft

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
