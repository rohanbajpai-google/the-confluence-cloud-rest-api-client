from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_body import ContentBody





T = TypeVar("T", bound="ContentTemplateBody")



@_attrs_define
class ContentTemplateBody:
    """ The body of the new content. Does not apply to attachments.
    Only one body format should be specified as the property for
    this object, e.g. `storage`.

    Note, `editor2` format is used by Atlassian only. `anonymous_export_view` is
    the same as `export_view` format but only content viewable by an anonymous
    user is included.

        Attributes:
            view (Union[Unset, ContentBody]):
            export_view (Union[Unset, ContentBody]):
            styled_view (Union[Unset, ContentBody]):
            storage (Union[Unset, ContentBody]):
            editor (Union[Unset, ContentBody]):
            editor2 (Union[Unset, ContentBody]):
            wiki (Union[Unset, ContentBody]):
            atlas_doc_format (Union[Unset, ContentBody]):
            anonymous_export_view (Union[Unset, ContentBody]):
     """

    view: Union[Unset, 'ContentBody'] = UNSET
    export_view: Union[Unset, 'ContentBody'] = UNSET
    styled_view: Union[Unset, 'ContentBody'] = UNSET
    storage: Union[Unset, 'ContentBody'] = UNSET
    editor: Union[Unset, 'ContentBody'] = UNSET
    editor2: Union[Unset, 'ContentBody'] = UNSET
    wiki: Union[Unset, 'ContentBody'] = UNSET
    atlas_doc_format: Union[Unset, 'ContentBody'] = UNSET
    anonymous_export_view: Union[Unset, 'ContentBody'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_body import ContentBody
        view: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.view, Unset):
            view = self.view.to_dict()

        export_view: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.export_view, Unset):
            export_view = self.export_view.to_dict()

        styled_view: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.styled_view, Unset):
            styled_view = self.styled_view.to_dict()

        storage: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.storage, Unset):
            storage = self.storage.to_dict()

        editor: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.editor, Unset):
            editor = self.editor.to_dict()

        editor2: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.editor2, Unset):
            editor2 = self.editor2.to_dict()

        wiki: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.wiki, Unset):
            wiki = self.wiki.to_dict()

        atlas_doc_format: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.atlas_doc_format, Unset):
            atlas_doc_format = self.atlas_doc_format.to_dict()

        anonymous_export_view: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.anonymous_export_view, Unset):
            anonymous_export_view = self.anonymous_export_view.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if view is not UNSET:
            field_dict["view"] = view
        if export_view is not UNSET:
            field_dict["export_view"] = export_view
        if styled_view is not UNSET:
            field_dict["styled_view"] = styled_view
        if storage is not UNSET:
            field_dict["storage"] = storage
        if editor is not UNSET:
            field_dict["editor"] = editor
        if editor2 is not UNSET:
            field_dict["editor2"] = editor2
        if wiki is not UNSET:
            field_dict["wiki"] = wiki
        if atlas_doc_format is not UNSET:
            field_dict["atlas_doc_format"] = atlas_doc_format
        if anonymous_export_view is not UNSET:
            field_dict["anonymous_export_view"] = anonymous_export_view

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_body import ContentBody
        d = dict(src_dict)
        _view = d.pop("view", UNSET)
        view: Union[Unset, ContentBody]
        if isinstance(_view,  Unset):
            view = UNSET
        else:
            view = ContentBody.from_dict(_view)




        _export_view = d.pop("export_view", UNSET)
        export_view: Union[Unset, ContentBody]
        if isinstance(_export_view,  Unset):
            export_view = UNSET
        else:
            export_view = ContentBody.from_dict(_export_view)




        _styled_view = d.pop("styled_view", UNSET)
        styled_view: Union[Unset, ContentBody]
        if isinstance(_styled_view,  Unset):
            styled_view = UNSET
        else:
            styled_view = ContentBody.from_dict(_styled_view)




        _storage = d.pop("storage", UNSET)
        storage: Union[Unset, ContentBody]
        if isinstance(_storage,  Unset):
            storage = UNSET
        else:
            storage = ContentBody.from_dict(_storage)




        _editor = d.pop("editor", UNSET)
        editor: Union[Unset, ContentBody]
        if isinstance(_editor,  Unset):
            editor = UNSET
        else:
            editor = ContentBody.from_dict(_editor)




        _editor2 = d.pop("editor2", UNSET)
        editor2: Union[Unset, ContentBody]
        if isinstance(_editor2,  Unset):
            editor2 = UNSET
        else:
            editor2 = ContentBody.from_dict(_editor2)




        _wiki = d.pop("wiki", UNSET)
        wiki: Union[Unset, ContentBody]
        if isinstance(_wiki,  Unset):
            wiki = UNSET
        else:
            wiki = ContentBody.from_dict(_wiki)




        _atlas_doc_format = d.pop("atlas_doc_format", UNSET)
        atlas_doc_format: Union[Unset, ContentBody]
        if isinstance(_atlas_doc_format,  Unset):
            atlas_doc_format = UNSET
        else:
            atlas_doc_format = ContentBody.from_dict(_atlas_doc_format)




        _anonymous_export_view = d.pop("anonymous_export_view", UNSET)
        anonymous_export_view: Union[Unset, ContentBody]
        if isinstance(_anonymous_export_view,  Unset):
            anonymous_export_view = UNSET
        else:
            anonymous_export_view = ContentBody.from_dict(_anonymous_export_view)




        content_template_body = cls(
            view=view,
            export_view=export_view,
            styled_view=styled_view,
            storage=storage,
            editor=editor,
            editor2=editor2,
            wiki=wiki,
            atlas_doc_format=atlas_doc_format,
            anonymous_export_view=anonymous_export_view,
        )


        content_template_body.additional_properties = d
        return content_template_body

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
