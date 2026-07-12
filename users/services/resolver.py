from .strategies import EmailStrategy, PhoneStrategy, UsernameStrategy

class IdentifierResolver:
    _strategies = [EmailStrategy(), PhoneStrategy(), UsernameStrategy()]
    
    @staticmethod
    def resolve(identifier: str) -> str:
        for strategy in IdentifierResolver._strategies:
            if strategy.is_match(identifier):
                return strategy.get_field_name()
        raise ValueError("No matching strategy found for the given identifier.")
    