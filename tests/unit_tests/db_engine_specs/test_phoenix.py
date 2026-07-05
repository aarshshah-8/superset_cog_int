# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

from typing import Optional

import pytest

from superset.constants import TimeGrain


@pytest.mark.parametrize(
    "time_grain,expected",
    [
        (None, "my_col"),
        (
            TimeGrain.SECOND,
            "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'SECOND') AS TIMESTAMP)",
        ),
        (
            TimeGrain.MINUTE,
            "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'MINUTE') AS TIMESTAMP)",
        ),
        (
            TimeGrain.HOUR,
            "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'HOUR') AS TIMESTAMP)",
        ),
        (TimeGrain.DAY, "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'DAY') AS DATE)"),
        (TimeGrain.WEEK, "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'WEEK') AS DATE)"),
        (
            TimeGrain.MONTH,
            "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'MONTH') AS DATE)",
        ),
        (
            TimeGrain.QUARTER,
            "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'QUARTER') AS DATE)",
        ),
        (TimeGrain.YEAR, "CAST(TRUNC(CAST(my_col AS TIMESTAMP), 'YEAR') AS DATE)"),
    ],
)
def test_time_grain_expressions(time_grain: Optional[str], expected: str) -> None:
    """
    Test that time grain expressions generate the expected SQL.
    """
    from superset.db_engine_specs.phoenix import PhoenixEngineSpec

    actual = PhoenixEngineSpec._time_grain_expressions[time_grain].format(col="my_col")
    assert actual == expected
