from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.audit_record_create_author import AuditRecordCreateAuthor
  from ..models.changed_value import ChangedValue
  from ..models.affected_object import AffectedObject





T = TypeVar("T", bound="AuditRecordCreate")



@_attrs_define
class AuditRecordCreate:
    """ 
        Attributes:
            remote_address (str): The IP address of the computer where the event was initiated from.
            author (Union[Unset, AuditRecordCreateAuthor]): The user that actioned the event. If `author` is not specified,
                then all
                `author` properties will be set to null/empty, except for `type` which
                will be set to 'user'.
            creation_date (Union[Unset, int]): The creation date-time of the audit record, as a timestamp. This is converted
                to a date-time display in the Confluence UI. If the `creationDate` is not
                specified, then it will be set to the timestamp for the current date-time.
            summary (Union[Unset, str]): The summary of the event, which is displayed in the 'Change' column on
                the audit log in the Confluence UI.
            description (Union[Unset, str]): A long description of the event, which is displayed in the 'Description'
                field on the audit log in the Confluence UI.
            category (Union[Unset, str]): The category of the event, which is displayed in the 'Event type' column
                on the audit log in the Confluence UI.
            sys_admin (Union[Unset, bool]): Indicates whether the event was actioned by a system administrator. Default:
                False.
            affected_object (Union[Unset, AffectedObject]):
            changed_values (Union[Unset, list['ChangedValue']]): The values that were changed in the event.
            associated_objects (Union[Unset, list['AffectedObject']]): Objects that were associated with the event. For
                example, if the event
                was a space permission change then the associated object would be the
                space.
     """

    remote_address: str
    author: Union[Unset, 'AuditRecordCreateAuthor'] = UNSET
    creation_date: Union[Unset, int] = UNSET
    summary: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    category: Union[Unset, str] = UNSET
    sys_admin: Union[Unset, bool] = False
    affected_object: Union[Unset, 'AffectedObject'] = UNSET
    changed_values: Union[Unset, list['ChangedValue']] = UNSET
    associated_objects: Union[Unset, list['AffectedObject']] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.audit_record_create_author import AuditRecordCreateAuthor
        from ..models.changed_value import ChangedValue
        from ..models.affected_object import AffectedObject
        remote_address = self.remote_address

        author: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.author, Unset):
            author = self.author.to_dict()

        creation_date = self.creation_date

        summary = self.summary

        description = self.description

        category = self.category

        sys_admin = self.sys_admin

        affected_object: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.affected_object, Unset):
            affected_object = self.affected_object.to_dict()

        changed_values: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.changed_values, Unset):
            changed_values = []
            for changed_values_item_data in self.changed_values:
                changed_values_item = changed_values_item_data.to_dict()
                changed_values.append(changed_values_item)



        associated_objects: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.associated_objects, Unset):
            associated_objects = []
            for associated_objects_item_data in self.associated_objects:
                associated_objects_item = associated_objects_item_data.to_dict()
                associated_objects.append(associated_objects_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "remoteAddress": remote_address,
        })
        if author is not UNSET:
            field_dict["author"] = author
        if creation_date is not UNSET:
            field_dict["creationDate"] = creation_date
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description
        if category is not UNSET:
            field_dict["category"] = category
        if sys_admin is not UNSET:
            field_dict["sysAdmin"] = sys_admin
        if affected_object is not UNSET:
            field_dict["affectedObject"] = affected_object
        if changed_values is not UNSET:
            field_dict["changedValues"] = changed_values
        if associated_objects is not UNSET:
            field_dict["associatedObjects"] = associated_objects

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_record_create_author import AuditRecordCreateAuthor
        from ..models.changed_value import ChangedValue
        from ..models.affected_object import AffectedObject
        d = dict(src_dict)
        remote_address = d.pop("remoteAddress")

        _author = d.pop("author", UNSET)
        author: Union[Unset, AuditRecordCreateAuthor]
        if isinstance(_author,  Unset):
            author = UNSET
        else:
            author = AuditRecordCreateAuthor.from_dict(_author)




        creation_date = d.pop("creationDate", UNSET)

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        category = d.pop("category", UNSET)

        sys_admin = d.pop("sysAdmin", UNSET)

        _affected_object = d.pop("affectedObject", UNSET)
        affected_object: Union[Unset, AffectedObject]
        if isinstance(_affected_object,  Unset):
            affected_object = UNSET
        else:
            affected_object = AffectedObject.from_dict(_affected_object)




        changed_values = []
        _changed_values = d.pop("changedValues", UNSET)
        for changed_values_item_data in (_changed_values or []):
            changed_values_item = ChangedValue.from_dict(changed_values_item_data)



            changed_values.append(changed_values_item)


        associated_objects = []
        _associated_objects = d.pop("associatedObjects", UNSET)
        for associated_objects_item_data in (_associated_objects or []):
            associated_objects_item = AffectedObject.from_dict(associated_objects_item_data)



            associated_objects.append(associated_objects_item)


        audit_record_create = cls(
            remote_address=remote_address,
            author=author,
            creation_date=creation_date,
            summary=summary,
            description=description,
            category=category,
            sys_admin=sys_admin,
            affected_object=affected_object,
            changed_values=changed_values,
            associated_objects=associated_objects,
        )


        audit_record_create.additional_properties = d
        return audit_record_create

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
