from abc import ABC, abstractmethod
import re

class IdentifierStrategy(ABC):
    @abstractmethod
    def is_match(self, identifier: str) -> bool:
        pass

    @abstractmethod
    def get_field_name(self) -> str:
        pass

class EmailStrategy(IdentifierStrategy):
    def is_match(self, identifier: str) -> bool:
        return "@" in identifier

    def get_field_name(self) -> str:
        return "email"

class PhoneStrategy(IdentifierStrategy):
    def is_match(self, identifier: str) -> bool:
        return bool(re.match(r'^\d{10}$', identifier))

    def get_field_name(self) -> str:
        return "phone"

class UsernameStrategy(IdentifierStrategy):
    def is_match(self, identifier: str) -> bool:
        return not (EmailStrategy().is_match(identifier) or PhoneStrategy().is_match(identifier))

    def get_field_name(self) -> str:
        return "username"
