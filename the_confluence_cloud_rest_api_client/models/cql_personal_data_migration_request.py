from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="CQLPersonalDataMigrationRequest")



@_attrs_define
class CQLPersonalDataMigrationRequest:
    """ The CQL queries to be converted.

        Attributes:
            query_strings (list[str]): A list of queries with user identifiers. Maximum of 100 queries. Example: ['type =
                page and creator != admin and space = DEV'].
     """

    query_strings: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        query_strings = self.query_strings




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "queryStrings": query_strings,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query_strings = cast(list[str], d.pop("queryStrings"))


        cql_personal_data_migration_request = cls(
            query_strings=query_strings,
        )


        cql_personal_data_migration_request.additional_properties = d
        return cql_personal_data_migration_request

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
