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
  from ..models.content_template_create_space_type_0 import ContentTemplateCreateSpaceType0
  from ..models.content_template_body_create import ContentTemplateBodyCreate
  from ..models.label import Label





T = TypeVar("T", bound="ContentTemplateCreate")



@_attrs_define
class ContentTemplateCreate:
    """ This object is used to create content templates.

        Attributes:
            name (str): The name of the new template.
            template_type (str): The type of the new template. Set to `page`.
            body (ContentTemplateBodyCreate): The body of the new content. Does not apply to attachments.
                Only one body format should be specified as the property for
                this object, e.g. `storage`.

                Note, `editor2` format is used by Atlassian only. `anonymous_export_view` is
                the same as `export_view` format but only content viewable by an anonymous
                user is included.
            description (Union[Unset, str]): A description of the new template.
            labels (Union[Unset, list['Label']]): Labels for the new template.
            space (Union['ContentTemplateCreateSpaceType0', None, Unset]): The key for the space of the new template. Only
                applies to space templates.
                If the spaceKey is not specified, the template will be created as a global
                template.
     """

    name: str
    template_type: str
    body: 'ContentTemplateBodyCreate'
    description: Union[Unset, str] = UNSET
    labels: Union[Unset, list['Label']] = UNSET
    space: Union['ContentTemplateCreateSpaceType0', None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_template_create_space_type_0 import ContentTemplateCreateSpaceType0
        from ..models.content_template_body_create import ContentTemplateBodyCreate
        from ..models.label import Label
        name = self.name

        template_type = self.template_type

        body = self.body.to_dict()

        description = self.description

        labels: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.labels, Unset):
            labels = []
            for labels_item_data in self.labels:
                labels_item = labels_item_data.to_dict()
                labels.append(labels_item)



        space: Union[None, Unset, dict[str, Any]]
        if isinstance(self.space, Unset):
            space = UNSET
        elif isinstance(self.space, ContentTemplateCreateSpaceType0):
            space = self.space.to_dict()
        else:
            space = self.space


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "templateType": template_type,
            "body": body,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if labels is not UNSET:
            field_dict["labels"] = labels
        if space is not UNSET:
            field_dict["space"] = space

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_template_create_space_type_0 import ContentTemplateCreateSpaceType0
        from ..models.content_template_body_create import ContentTemplateBodyCreate
        from ..models.label import Label
        d = dict(src_dict)
        name = d.pop("name")

        template_type = d.pop("templateType")

        body = ContentTemplateBodyCreate.from_dict(d.pop("body"))




        description = d.pop("description", UNSET)

        labels = []
        _labels = d.pop("labels", UNSET)
        for labels_item_data in (_labels or []):
            labels_item = Label.from_dict(labels_item_data)



            labels.append(labels_item)


        def _parse_space(data: object) -> Union['ContentTemplateCreateSpaceType0', None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                space_type_0 = ContentTemplateCreateSpaceType0.from_dict(data)



                return space_type_0
            except: # noqa: E722
                pass
            return cast(Union['ContentTemplateCreateSpaceType0', None, Unset], data)

        space = _parse_space(d.pop("space", UNSET))


        content_template_create = cls(
            name=name,
            template_type=template_type,
            body=body,
            description=description,
            labels=labels,
            space=space,
        )


        content_template_create.additional_properties = d
        return content_template_create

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
