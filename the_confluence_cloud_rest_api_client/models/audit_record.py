from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.audit_record_author import AuditRecordAuthor
  from ..models.changed_value import ChangedValue
  from ..models.affected_object import AffectedObject





T = TypeVar("T", bound="AuditRecord")



@_attrs_define
class AuditRecord:
    """ 
        Attributes:
            author (AuditRecordAuthor):
            remote_address (str):
            creation_date (int): The creation date-time of the audit record, as a timestamp.
            summary (str):
            description (str):
            category (str):
            sys_admin (bool):
            affected_object (AffectedObject):
            changed_values (list['ChangedValue']):
            associated_objects (list['AffectedObject']):
            super_admin (Union[Unset, bool]):
     """

    author: 'AuditRecordAuthor'
    remote_address: str
    creation_date: int
    summary: str
    description: str
    category: str
    sys_admin: bool
    affected_object: 'AffectedObject'
    changed_values: list['ChangedValue']
    associated_objects: list['AffectedObject']
    super_admin: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.audit_record_author import AuditRecordAuthor
        from ..models.changed_value import ChangedValue
        from ..models.affected_object import AffectedObject
        author = self.author.to_dict()

        remote_address = self.remote_address

        creation_date = self.creation_date

        summary = self.summary

        description = self.description

        category = self.category

        sys_admin = self.sys_admin

        affected_object = self.affected_object.to_dict()

        changed_values = []
        for changed_values_item_data in self.changed_values:
            changed_values_item = changed_values_item_data.to_dict()
            changed_values.append(changed_values_item)



        associated_objects = []
        for associated_objects_item_data in self.associated_objects:
            associated_objects_item = associated_objects_item_data.to_dict()
            associated_objects.append(associated_objects_item)



        super_admin = self.super_admin


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "author": author,
            "remoteAddress": remote_address,
            "creationDate": creation_date,
            "summary": summary,
            "description": description,
            "category": category,
            "sysAdmin": sys_admin,
            "affectedObject": affected_object,
            "changedValues": changed_values,
            "associatedObjects": associated_objects,
        })
        if super_admin is not UNSET:
            field_dict["superAdmin"] = super_admin

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_record_author import AuditRecordAuthor
        from ..models.changed_value import ChangedValue
        from ..models.affected_object import AffectedObject
        d = dict(src_dict)
        author = AuditRecordAuthor.from_dict(d.pop("author"))




        remote_address = d.pop("remoteAddress")

        creation_date = d.pop("creationDate")

        summary = d.pop("summary")

        description = d.pop("description")

        category = d.pop("category")

        sys_admin = d.pop("sysAdmin")

        affected_object = AffectedObject.from_dict(d.pop("affectedObject"))




        changed_values = []
        _changed_values = d.pop("changedValues")
        for changed_values_item_data in (_changed_values):
            changed_values_item = ChangedValue.from_dict(changed_values_item_data)



            changed_values.append(changed_values_item)


        associated_objects = []
        _associated_objects = d.pop("associatedObjects")
        for associated_objects_item_data in (_associated_objects):
            associated_objects_item = AffectedObject.from_dict(associated_objects_item_data)



            associated_objects.append(associated_objects_item)


        super_admin = d.pop("superAdmin", UNSET)

        audit_record = cls(
            author=author,
            remote_address=remote_address,
            creation_date=creation_date,
            summary=summary,
            description=description,
            category=category,
            sys_admin=sys_admin,
            affected_object=affected_object,
            changed_values=changed_values,
            associated_objects=associated_objects,
            super_admin=super_admin,
        )


        audit_record.additional_properties = d
        return audit_record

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
