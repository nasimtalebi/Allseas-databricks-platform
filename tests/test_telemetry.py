from datetime import date
import pytest
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, DateType

from src.transformations.telemetry import clean_telemetry_df


@pytest.fixture(scope="session")
def spark():
    session = (
        SparkSession.builder.master("local[1]")
        .appName("AllseasTelemetryUnitTests")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    yield session
    session.stop()


def test_clean_telemetry_removes_duplicates_and_invalid_rows(spark):
    schema = StructType([
        StructField("event_id", StringType(), False),
        StructField("vessel_name", StringType(), False),
        StructField("event_date", DateType(), False),
        StructField("pressure_bar", DoubleType(), False),
        StructField("fuel_tons", DoubleType(), False),
    ])
    raw_rows = [
        ("E-1", "Pioneering Spirit", date(2026, 12, 15), 120.0, 45.0),
        ("E-1", "Pioneering Spirit", date(2026, 12, 15), 120.0, 45.0),  # Duplicate
        ("E-2", "Lorelay",           date(2026, 12, 15), -5.0,  30.0),  # Invalid pressure
        ("E-3", "Solitaire",         date(2026, 12, 15), 115.0, -2.0),  # Invalid fuel
    ]
    df_raw = spark.createDataFrame(raw_rows, schema=schema)
    df_clean = clean_telemetry_df(df_raw)

    rows = df_clean.collect()
    assert len(rows) == 1
    assert rows[0]["event_id"] == "E-1"