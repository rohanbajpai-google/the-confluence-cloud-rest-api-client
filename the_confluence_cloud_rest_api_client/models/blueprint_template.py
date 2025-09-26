from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.blueprint_template_expandable import BlueprintTemplateExpandable
  from ..models.content_template_body import ContentTemplateBody
  from ..models.generic_links import GenericLinks
  from ..models.blueprint_template_original_template import BlueprintTemplateOriginalTemplate
  from ..models.blueprint_template_space import BlueprintTemplateSpace
  from ..models.label import Label





T = TypeVar("T", bound="BlueprintTemplate")



@_attrs_define
class BlueprintTemplate:
    """ 
        Attributes:
            template_id (str):
            original_template (BlueprintTemplateOriginalTemplate):
            referencing_blueprint (str):
            name (str):
            description (str):
            labels (list['Label']):
            template_type (str):
            field_links (GenericLinks):
            space (Union[Unset, BlueprintTemplateSpace]):
            editor_version (Union[Unset, str]):
            body (Union[Unset, ContentTemplateBody]): The body of the new content. Does not apply to attachments.
                Only one body format should be specified as the property for
                this object, e.g. `storage`.

                Note, `editor2` format is used by Atlassian only. `anonymous_export_view` is
                the same as `export_view` format but only content viewable by an anonymous
                user is included.
            field_expandable (Union[Unset, BlueprintTemplateExpandable]):
     """

    template_id: str
    original_template: 'BlueprintTemplateOriginalTemplate'
    referencing_blueprint: str
    name: str
    description: str
    labels: list['Label']
    template_type: str
    field_links: 'GenericLinks'
    space: Union[Unset, 'BlueprintTemplateSpace'] = UNSET
    editor_version: Union[Unset, str] = UNSET
    body: Union[Unset, 'ContentTemplateBody'] = UNSET
    field_expandable: Union[Unset, 'BlueprintTemplateExpandable'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.blueprint_template_expandable import BlueprintTemplateExpandable
        from ..models.content_template_body import ContentTemplateBody
        from ..models.generic_links import GenericLinks
        from ..models.blueprint_template_original_template import BlueprintTemplateOriginalTemplate
        from ..models.blueprint_template_space import BlueprintTemplateSpace
        from ..models.label import Label
        template_id = self.template_id

        original_template = self.original_template.to_dict()

        referencing_blueprint = self.referencing_blueprint

        name = self.name

        description = self.description

        labels = []
        for labels_item_data in self.labels:
            labels_item = labels_item_data.to_dict()
            labels.append(labels_item)



        template_type = self.template_type

        field_links = self.field_links.to_dict()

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
            "originalTemplate": original_template,
            "referencingBlueprint": referencing_blueprint,
            "name": name,
            "description": description,
            "labels": labels,
            "templateType": template_type,
            "_links": field_links,
        })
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
        from ..models.blueprint_template_expandable import BlueprintTemplateExpandable
        from ..models.content_template_body import ContentTemplateBody
        from ..models.generic_links import GenericLinks
        from ..models.blueprint_template_original_template import BlueprintTemplateOriginalTemplate
        from ..models.blueprint_template_space import BlueprintTemplateSpace
        from ..models.label import Label
        d = dict(src_dict)
        template_id = d.pop("templateId")

        original_template = BlueprintTemplateOriginalTemplate.from_dict(d.pop("originalTemplate"))




        referencing_blueprint = d.pop("referencingBlueprint")

        name = d.pop("name")

        description = d.pop("description")

        labels = []
        _labels = d.pop("labels")
        for labels_item_data in (_labels):
            labels_item = Label.from_dict(labels_item_data)



            labels.append(labels_item)


        template_type = d.pop("templateType")

        field_links = GenericLinks.from_dict(d.pop("_links"))




        _space = d.pop("space", UNSET)
        space: Union[Unset, BlueprintTemplateSpace]
        if isinstance(_space,  Unset):
            space = UNSET
        else:
            space = BlueprintTemplateSpace.from_dict(_space)




        editor_version = d.pop("editorVersion", UNSET)

        _body = d.pop("body", UNSET)
        body: Union[Unset, ContentTemplateBody]
        if isinstance(_body,  Unset):
            body = UNSET
        else:
            body = ContentTemplateBody.from_dict(_body)




        _field_expandable = d.pop("_expandable", UNSET)
        field_expandable: Union[Unset, BlueprintTemplateExpandable]
        if isinstance(_field_expandable,  Unset):
            field_expandable = UNSET
        else:
            field_expandable = BlueprintTemplateExpandable.from_dict(_field_expandable)




        blueprint_template = cls(
            template_id=template_id,
            original_template=original_template,
            referencing_blueprint=referencing_blueprint,
            name=name,
            description=description,
            labels=labels,
            template_type=template_type,
            field_links=field_links,
            space=space,
            editor_version=editor_version,
            body=body,
            field_expandable=field_expandable,
        )


        blueprint_template.additional_properties = d
        return blueprint_template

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
