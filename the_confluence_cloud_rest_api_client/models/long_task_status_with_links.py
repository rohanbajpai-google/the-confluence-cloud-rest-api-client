from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.long_task_status_with_links_additional_details import LongTaskStatusWithLinksAdditionalDetails
  from ..models.generic_links import GenericLinks
  from ..models.long_task_status_with_links_name import LongTaskStatusWithLinksName
  from ..models.message import Message





T = TypeVar("T", bound="LongTaskStatusWithLinks")



@_attrs_define
class LongTaskStatusWithLinks:
    """ Same as LongTaskStatus but with `_links` property.

    Status keys:

    - `ERROR_UNKNOWN` - Generic error
    - `ERROR_LOCK_FAILED` - Could not get the lock on destination space
    - `ERROR_RELINK` - Error when relink pages/attachments
    - `ERROR_COPY_PAGE` - Error while copying 1 page
    - `WARN_RENAME_PAGE` - Warning page is rename during copy
    - `WARN_IGNORE_COPY_PERMISSION` - Warning could not copy permission
    - `WARN_IGNORE_COPY_ATTACHMENT` - Warning could not copy attachment
    - `WARN_IGNORE_DELETE_PAGE` - Warning ignoring delete of a non agreed on page
    - `STATUS_COPIED_PAGES` - Message total pages are copied
    - `STATUS_COPYING_PAGES` - Message copy pages
    - `STATUS_RELINK_PAGES` - Message relink pages/attachments
    - `STATUS_DELETING_PAGES` - Message delete pages
    - `STATUS_DELETED_PAGES` - Message total pages are deleted
    - `STATUS_MOVING_PAGES` - Message move pages
    - `WARN_IGNORE_VIEW_RESTRICTED` - Permission changed - view restricted
    - `WARN_IGNORE_EDIT_RESTRICTED` - Permission changed - edit restricted
    - `INITIALIZING_TASK` - Message when initializing task
    - `UNKNOWN_STATUS` - Message when status is unknown

        Attributes:
            id (str):
            name (LongTaskStatusWithLinksName):
            elapsed_time (int):
            percentage_complete (int):
            successful (bool):
            finished (bool):
            messages (list['Message']):
            field_links (GenericLinks):
            ari (Union[Unset, str]): the ARI for the long task, based on its ID
            status (Union[Unset, str]):
            errors (Union[Unset, list['Message']]):
            additional_details (Union[Unset, LongTaskStatusWithLinksAdditionalDetails]):
     """

    id: str
    name: 'LongTaskStatusWithLinksName'
    elapsed_time: int
    percentage_complete: int
    successful: bool
    finished: bool
    messages: list['Message']
    field_links: 'GenericLinks'
    ari: Union[Unset, str] = UNSET
    status: Union[Unset, str] = UNSET
    errors: Union[Unset, list['Message']] = UNSET
    additional_details: Union[Unset, 'LongTaskStatusWithLinksAdditionalDetails'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.long_task_status_with_links_additional_details import LongTaskStatusWithLinksAdditionalDetails
        from ..models.generic_links import GenericLinks
        from ..models.long_task_status_with_links_name import LongTaskStatusWithLinksName
        from ..models.message import Message
        id = self.id

        name = self.name.to_dict()

        elapsed_time = self.elapsed_time

        percentage_complete = self.percentage_complete

        successful = self.successful

        finished = self.finished

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)



        field_links = self.field_links.to_dict()

        ari = self.ari

        status = self.status

        errors: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)



        additional_details: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.additional_details, Unset):
            additional_details = self.additional_details.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "elapsedTime": elapsed_time,
            "percentageComplete": percentage_complete,
            "successful": successful,
            "finished": finished,
            "messages": messages,
            "_links": field_links,
        })
        if ari is not UNSET:
            field_dict["ari"] = ari
        if status is not UNSET:
            field_dict["status"] = status
        if errors is not UNSET:
            field_dict["errors"] = errors
        if additional_details is not UNSET:
            field_dict["additionalDetails"] = additional_details

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.long_task_status_with_links_additional_details import LongTaskStatusWithLinksAdditionalDetails
        from ..models.generic_links import GenericLinks
        from ..models.long_task_status_with_links_name import LongTaskStatusWithLinksName
        from ..models.message import Message
        d = dict(src_dict)
        id = d.pop("id")

        name = LongTaskStatusWithLinksName.from_dict(d.pop("name"))




        elapsed_time = d.pop("elapsedTime")

        percentage_complete = d.pop("percentageComplete")

        successful = d.pop("successful")

        finished = d.pop("finished")

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in (_messages):
            messages_item = Message.from_dict(messages_item_data)



            messages.append(messages_item)


        field_links = GenericLinks.from_dict(d.pop("_links"))




        ari = d.pop("ari", UNSET)

        status = d.pop("status", UNSET)

        errors = []
        _errors = d.pop("errors", UNSET)
        for errors_item_data in (_errors or []):
            errors_item = Message.from_dict(errors_item_data)



            errors.append(errors_item)


        _additional_details = d.pop("additionalDetails", UNSET)
        additional_details: Union[Unset, LongTaskStatusWithLinksAdditionalDetails]
        if isinstance(_additional_details,  Unset):
            additional_details = UNSET
        else:
            additional_details = LongTaskStatusWithLinksAdditionalDetails.from_dict(_additional_details)




        long_task_status_with_links = cls(
            id=id,
            name=name,
            elapsed_time=elapsed_time,
            percentage_complete=percentage_complete,
            successful=successful,
            finished=finished,
            messages=messages,
            field_links=field_links,
            ari=ari,
            status=status,
            errors=errors,
            additional_details=additional_details,
        )


        long_task_status_with_links.additional_properties = d
        return long_task_status_with_links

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
