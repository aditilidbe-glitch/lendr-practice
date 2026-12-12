class LendrError(Exception):
    """Base class for every error Lendr raises on purpose."""


class UnknownBook(LendrError):
    pass


class UnknownMember(LendrError):
    pass


class NoLoan(LendrError):
    pass
