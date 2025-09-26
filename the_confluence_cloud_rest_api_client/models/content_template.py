from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.content_template_space import ContentTemplateSpace
  from ..models.content_template_expandable import ContentTemplateExpandable
  from ..models.content_template_body import ContentTemplateBody
  from ..models.generic_links import GenericLinks
  from ..models.label import Label
  from ..models.content_template_original_template import ContentTemplateOriginalTemplate





T = TypeVar("T", bound="ContentTemplate")



@_attrs_define
class ContentTemplate:
    """ 
        Attributes:
            template_id (str):
            name (str):
            description (str):
            labels (list['Label']):
            template_type (str):
            field_links (GenericLinks):
            original_template (Union[Unset, ContentTemplateOriginalTemplate]):
            referencing_blueprint (Union[Unset, str]):
            space (Union[Unset, ContentTemplateSpace]):
            editor_version (Union[Unset, str]):
            body (Union[Unset, ContentTemplateBody]): The body of the new content. Does not apply to attachments.
                Only one body format should be specified as the property for
                this object, e.g. `storage`.

                Note, `editor2` format is used by Atlassian only. `anonymous_export_view` is
                the same as `export_view` format but only content viewable by an anonymous
                user is included.
            field_expandable (Union[Unset, ContentTemplateExpandable]):
     """

    template_id: str
    name: str
    description: str
    labels: list['Label']
    template_type: str
    field_links: 'GenericLinks'
    original_template: Union[Unset, 'ContentTemplateOriginalTemplate'] = UNSET
    referencing_blueprint: Union[Unset, str] = UNSET
    space: Union[Unset, 'ContentTemplateSpace'] = UNSET
    editor_version: Union[Unset, str] = UNSET
    body: Union[Unset, 'ContentTemplateBody'] = UNSET
    field_expandable: Union[Unset, 'ContentTemplateExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_template_space import ContentTemplateSpace
        from ..models.content_template_expandable import ContentTemplateExpandable
        from ..models.content_template_body import ContentTemplateBody
        from ..models.generic_links import GenericLinks
        from ..models.label import Label
        from ..models.content_template_original_template import ContentTemplateOriginalTemplate
        template_id = self.template_id

        name = self.name

        description = self.description

        labels = []
        for labels_item_data in self.labels:
            labels_item = labels_item_data.to_dict()
            labels.append(labels_item)



        template_type = self.template_type

        field_links = self.field_links.to_dict()

        original_template: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.original_template, Unset):
            original_template = self.original_template.to_dict()

        referencing_blueprint = self.referencing_blueprint

        space: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.space, Unset):
            space = self.space.to_dict()

        editor_version = self.editor_version

        body: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.body, Unset):
            body = self.body.to_dict()

        field_expandable: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_expandable, Unset):
            field_expandable = self.field_expandable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "templateId": template_id,
            "name": name,
            "description": description,
            "labels": labels,
            "templateType": template_type,
            "_links": field_links,
        })
        if original_template is not UNSET:
            field_dict["originalTemplate"] = original_template
        if referencing_blueprint is not UNSET:
            field_dict["referencingBlueprint"] = referencing_blueprint
        if space is not UNSET:
            field_dict["space"] = space
        if editor_version is not UNSET:
            field_dict["editorVersion"] = editor_version
        if body is not UNSET:
            field_dict["body"] = body
        if field_expandable is not UNSET:
            field_dict["_expandable"] = field_expandable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_template_space import ContentTemplateSpace
        from ..models.content_template_expandable import ContentTemplateExpandable
        from ..models.content_template_body import ContentTemplateBody
        from ..models.generic_links import GenericLinks
        from ..models.label import Label
        from ..models.content_template_original_template import ContentTemplateOriginalTemplate
        d = dict(src_dict)
        template_id = d.pop("templateId")

        name = d.pop("name")

        description = d.pop("description")

        labels = []
        _labels = d.pop("labels")
        for labels_item_data in (_labels):
            labels_item = Label.from_dict(labels_item_data)



            labels.append(labels_item)


        template_type = d.pop("templateType")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        _original_template = d.pop("originalTemplate", UNSET)
        original_template: Union[Unset, ContentTemplateOriginalTemplate]
        if isinstance(_original_template,  Unset):
            original_template = UNSET
        else:
            original_template = ContentTemplateOriginalTemplate.from_dict(_original_template)




        referencing_blueprint = d.pop("referencingBlueprint", UNSET)

        _space = d.pop("space", UNSET)
        space: Union[Unset, ContentTemplateSpace]
        if isinstance(_space,  Unset):
            space = UNSET
        else:
            space = ContentTemplateSpace.from_dict(_space)




        editor_version = d.pop("editorVersion", UNSET)

        _body = d.pop("body", UNSET)
        body: Union[Unset, ContentTemplateBody]
        if isinstance(_body,  Unset):
            body = UNSET
        else:
            body = ContentTemplateBody.from_dict(_body)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, ContentTemplateExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = ContentTemplateExpandable.from_dict(_field_expandable)




        content_template = cls(
            template_id=template_id,
            name=name,
            description=description,
            labels=labels,
            template_type=template_type,
            field_links=field_links,
            original_template=original_template,
            referencing_blueprint=referencing_blueprint,
            space=space,
            editor_version=editor_version,
            body=body,
            field_expandable=field_expandable,
        )


        content_template.additional_properties = d
        return content_template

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
