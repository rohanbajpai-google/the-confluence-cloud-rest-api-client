from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_body_create_storage import ContentBodyCreateStorage
  from ..models.content_body_create import ContentBodyCreate





T = TypeVar("T", bound="ContentUpdateBody")



@_attrs_define
class ContentUpdateBody:
    """ The updated body of the content. Does not apply to attachments.
    If you are not sure how to generate these formats, you can create a page in the
    Confluence application, retrieve the content using [Get content](#api-content-get),
    and expand the desired content format, e.g. `expand=body.storage`.

        Attributes:
            view (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            export_view (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            styled_view (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            storage (Union[Unset, ContentBodyCreateStorage]): This object is used when creating or updating content.
            editor (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            editor2 (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            wiki (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            atlas_doc_format (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
            anonymous_export_view (Union[Unset, ContentBodyCreate]): This object is used when creating or updating content.
     """

    view: Union[Unset, 'ContentBodyCreate'] = UNSET
    export_view: Union[Unset, 'ContentBodyCreate'] = UNSET
    styled_view: Union[Unset, 'ContentBodyCreate'] = UNSET
    storage: Union[Unset, 'ContentBodyCreateStorage'] = UNSET
    editor: Union[Unset, 'ContentBodyCreate'] = UNSET
    editor2: Union[Unset, 'ContentBodyCreate'] = UNSET
    wiki: Union[Unset, 'ContentBodyCreate'] = UNSET
    atlas_doc_format: Union[Unset, 'ContentBodyCreate'] = UNSET
    anonymous_export_view: Union[Unset, 'ContentBodyCreate'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_body_create_storage import ContentBodyCreateStorage
        from ..models.content_body_create import ContentBodyCreate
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
        from ..models.content_body_create_storage import ContentBodyCreateStorage
        from ..models.content_body_create import ContentBodyCreate
        d = dict(src_dict)
        _view = d.pop("view", UNSET)
        view: Union[Unset, ContentBodyCreate]
        if isinstance(_view,  Unset):
            view = UNSET
        else:
            view = ContentBodyCreate.from_dict(_view)




        _export_view = d.pop("export_view", UNSET)
        export_view: Union[Unset, ContentBodyCreate]
        if isinstance(_export_view,  Unset):
            export_view = UNSET
        else:
            export_view = ContentBodyCreate.from_dict(_export_view)




        _styled_view = d.pop("styled_view", UNSET)
        styled_view: Union[Unset, ContentBodyCreate]
        if isinstance(_styled_view,  Unset):
            styled_view = UNSET
        else:
            styled_view = ContentBodyCreate.from_dict(_styled_view)




        _storage = d.pop("storage", UNSET)
        storage: Union[Unset, ContentBodyCreateStorage]
        if isinstance(_storage,  Unset):
            storage = UNSET
        else:
            storage = ContentBodyCreateStorage.from_dict(_storage)




        _editor = d.pop("editor", UNSET)
        editor: Union[Unset, ContentBodyCreate]
        if isinstance(_editor,  Unset):
            editor = UNSET
        else:
            editor = ContentBodyCreate.from_dict(_editor)




        _editor2 = d.pop("editor2", UNSET)
        editor2: Union[Unset, ContentBodyCreate]
        if isinstance(_editor2,  Unset):
            editor2 = UNSET
        else:
            editor2 = ContentBodyCreate.from_dict(_editor2)




        _wiki = d.pop("wiki", UNSET)
        wiki: Union[Unset, ContentBodyCreate]
        if isinstance(_wiki,  Unset):
            wiki = UNSET
        else:
            wiki = ContentBodyCreate.from_dict(_wiki)




        _atlas_doc_format = d.pop("atlas_doc_format", UNSET)
        atlas_doc_format: Union[Unset, ContentBodyCreate]
        if isinstance(_atlas_doc_format,  Unset):
            atlas_doc_format = UNSET
        else:
            atlas_doc_format = ContentBodyCreate.from_dict(_atlas_doc_format)




        _anonymous_export_view = d.pop("anonymous_export_view", UNSET)
        anonymous_export_view: Union[Unset, ContentBodyCreate]
        if isinstance(_anonymous_export_view,  Unset):
            anonymous_export_view = UNSET
        else:
            anonymous_export_view = ContentBodyCreate.from_dict(_anonymous_export_view)




        content_update_body = cls(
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


        content_update_body.additional_properties = d
        return content_update_body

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
