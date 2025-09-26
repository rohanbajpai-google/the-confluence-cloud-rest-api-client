from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import Union

if TYPE_CHECKING:
  from ..models.generic_links import GenericLinks





T = TypeVar("T", bound="Task")



@_attrs_define
class Task:
    """ 
        Attributes:
            global_id (int):
            id (int):
            content_id (int):
            status (str):
            creator (str):
            create_date (int):
            title (Union[Unset, str]):
            description (Union[Unset, str]):
            body (Union[Unset, str]):
            assignee (Union[Unset, str]):
            complete_user (Union[Unset, str]):
            due_date (Union[Unset, int]):
            update_date (Union[Unset, int]):
            complete_date (Union[Unset, int]):
            field_links (Union[Unset, GenericLinks]):
     """

    global_id: int
    id: int
    content_id: int
    status: str
    creator: str
    create_date: int
    title: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    body: Union[Unset, str] = UNSET
    assignee: Union[Unset, str] = UNSET
    complete_user: Union[Unset, str] = UNSET
    due_date: Union[Unset, int] = UNSET
    update_date: Union[Unset, int] = UNSET
    complete_date: Union[Unset, int] = UNSET
    field_links: Union[Unset, 'GenericLinks'] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.generic_links import GenericLinks
        global_id = self.global_id

        id = self.id

        content_id = self.content_id

        status = self.status

        creator = self.creator

        create_date = self.create_date

        title = self.title

        description = self.description

        body = self.body

        assignee = self.assignee

        complete_user = self.complete_user

        due_date = self.due_date

        update_date = self.update_date

        complete_date = self.complete_date

        field_links: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "globalId": global_id,
            "id": id,
            "contentId": content_id,
            "status": status,
            "creator": creator,
            "createDate": create_date,
        })
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if body is not UNSET:
            field_dict["body"] = body
        if assignee is not UNSET:
            field_dict["assignee"] = assignee
        if complete_user is not UNSET:
            field_dict["completeUser"] = complete_user
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if update_date is not UNSET:
            field_dict["updateDate"] = update_date
        if complete_date is not UNSET:
            field_dict["completeDate"] = complete_date
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_links import GenericLinks
        d = dict(src_dict)
        global_id = d.pop("globalId")

        id = d.pop("id")

        content_id = d.pop("contentId")

        status = d.pop("status")

        creator = d.pop("creator")

        create_date = d.pop("createDate")

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

        body = d.pop("body", UNSET)

        assignee = d.pop("assignee", UNSET)

        complete_user = d.pop("completeUser", UNSET)

        due_date = d.pop("dueDate", UNSET)

        update_date = d.pop("updateDate", UNSET)

        complete_date = d.pop("completeDate", UNSET)

        _field_links = d.pop("_links", UNSET)
        field_links: Union[Unset, GenericLinks]
        if isinstance(_field_links,  Unset):
            field_links = UNSET
        else:
            field_links = GenericLinks.from_dict(_field_links)




        task = cls(
            global_id=global_id,
            id=id,
            content_id=content_id,
            status=status,
            creator=creator,
            create_date=create_date,
            title=title,
            description=description,
            body=body,
            assignee=assignee,
            complete_user=complete_user,
            due_date=due_date,
            update_date=update_date,
            complete_date=complete_date,
            field_links=field_links,
        )


        task.additional_properties = d
        return task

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
