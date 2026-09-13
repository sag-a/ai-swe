from datetime import datetime

from sqlalchemy import ForeignKey, MetaData
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    metadata = MetaData(schema="ai_swe_db")

class DatasetModel(Base):
    __tablename__ = "dataset"

    id: Mapped[str] = mapped_column(primary_key=True)
    df_bytes: Mapped[bytes]
    profile_json: Mapped[str]
    created_timestamp: Mapped[datetime]
    dataset_name: Mapped[str]
    content_hash: Mapped[str]



class ColumnProfileModel(Base):
    __tablename__ = "column_profile"

    dataset_id: Mapped[str] = mapped_column(ForeignKey("ai_swe_db.dataset.id"), primary_key=True)
    column_name: Mapped[str] = mapped_column(primary_key=True)
    inferred_type: Mapped[str]
    null_count: Mapped[int]
    null_percentage: Mapped[float]
    distinct_count: Mapped[int]
    sample_values: Mapped[str]
    min_value: Mapped[float | None] = mapped_column(default=None)
    max_value: Mapped[float | None] = mapped_column(default=None)
    mean_value: Mapped[float | None] = mapped_column(default=None)
    is_empty: Mapped[bool]
    has_whitespace_values: Mapped[bool]
    looks_numeric_but_is_text: Mapped[bool]