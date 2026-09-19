import pandas as pd
from pandas import DataFrame

from app.core.dataset import ColumnProfile, DatasetProfile

SAMPLES = 3
NUMERIC_TEXT_THRESHOLD = 0.9
def profiling_service(df: DataFrame) -> DatasetProfile:
    """
    Build a DatasetProfile from an uploaded dataset.

    Args:
        df: the parsed dataframe
    Returns:
        DatasetProfile
    """
    rows=len(df)
    columns = []
    for column_name, series in df.items():
        columns.append(build_column_profile(column_name, series, rows)) 
        #name = the column's header, s = every value in that column, top to bottom.



    return DatasetProfile(
    rows=len(df),
    cols=len(df.columns),
    duplicate_row_count=int(df.duplicated().sum()),
    null_row_count=int(df.isna().any(axis=1).sum()),
    columns=columns,
)



def build_column_profile(name: str, s: pd.Series, rows:int) -> ColumnProfile:
    non_null = s.dropna() 
    inferred_type = str(s.dtype)
    null_count = int(s.isna().sum()) 

    if rows:   
        null_percentage = null_count / rows * 100  # percentage
    else:
        null_percentage = 0
    distinct_count = int(s.nunique())
    sample_values = [str(v) for v in non_null.head(SAMPLES)]
    min_value = None
    max_value = None
    mean_value = None
    if pd.api.types.is_numeric_dtype(s) and not non_null.empty:
        min_value = float(non_null.min())
        max_value = float(non_null.max())
        mean_value = float(non_null.mean())
    is_empty = bool(s.isna().all())
    values = non_null.astype(str)
    has_whitespace_values = bool((values != values.str.strip()).any())
    looks_numeric_but_is_text = False
    if not pd.api.types.is_numeric_dtype(s) and not non_null.empty:
        parsed = pd.to_numeric(non_null, errors="coerce")
        looks_numeric_but_is_text = bool(parsed.notna().mean() >= NUMERIC_TEXT_THRESHOLD)

    return ColumnProfile(column_name=name,
                        inferred_type=inferred_type,
                         null_count=null_count,
                         null_percentage=null_percentage,
                         distinct_count=distinct_count,
                         sample_values=sample_values,
                         min_value=min_value,
                         max_value=max_value,
                         mean_value=mean_value,
                         is_empty=is_empty,
                         has_whitespace_values=has_whitespace_values,
                         looks_numeric_but_is_text=looks_numeric_but_is_text)
