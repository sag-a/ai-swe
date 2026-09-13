class DatasetError(Exception):
    """Something went wrong with the uploaded dataset."""

class UnparseableDatasetException(DatasetError):
    """File is not a csv."""

class EmptyDatasetError(DatasetError):
    """The dataset is empty."""

class FileTooLargeError(DatasetError): 
    """File is too large """

class DatasetNotFoundError(DatasetError):
    """Dataset not found"""


class DuplicateDatasetError(DatasetError):
    """Duplicate dataset"""

class DatasetCorruptedError(DatasetError):
    """Corrupted dataset"""