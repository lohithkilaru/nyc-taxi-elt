"""Snowflake connection and cached queries for the dashboard."""

import os
from pathlib import Path

import pandas as pd
import snowflake.connector
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _private_key_path() -> str:
    """Resolve the key path from .env, which is written relative to the dbt/ folder."""
    path = Path(os.environ.get("SNOWFLAKE_PRIVATE_KEY_PATH", "../include/keys/rsa_key.p8"))
    if not path.is_absolute():
        path = (PROJECT_ROOT / "dbt" / path).resolve()
    return str(path)


@st.cache_resource
def get_connection():
    """Open one Snowflake connection and reuse it across page loads."""
    return snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        authenticator="SNOWFLAKE_JWT",
        private_key_file=_private_key_path(),
        role="TRANSFORMER",
        warehouse="TRANSFORM_WH",
        database="NYC_TAXI",
        schema="MARTS",
    )


@st.cache_data(ttl=3600)
def run_query(sql: str) -> pd.DataFrame:
    """Run a query and return the result as a DataFrame, cached for one hour."""
    with get_connection().cursor() as cursor:
        cursor.execute(sql)
        df = cursor.fetch_pandas_all()
    df.columns = [col.lower() for col in df.columns]
    return df
