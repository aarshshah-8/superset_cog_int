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
        (TimeGrain.SECOND, "date_trunc('second', my_col)"),
        (TimeGrain.MINUTE, "date_trunc('minute', my_col)"),
        (TimeGrain.HOUR, "date_trunc('hour', my_col)"),
        (TimeGrain.DAY, "date_trunc('day', my_col)"),
        (TimeGrain.WEEK, "date_trunc('week', my_col)"),
        (TimeGrain.MONTH, "date_trunc('month', my_col)"),
        (TimeGrain.QUARTER, "date_trunc('quarter', my_col)"),
        (TimeGrain.YEAR, "date_trunc('year', my_col)"),
        (
            TimeGrain.WEEK_ENDING_SATURDAY,
            "date_trunc('week', my_col + interval '1 day') + interval '5 days'",
        ),
        (
            TimeGrain.WEEK_STARTING_SUNDAY,
            "date_trunc('week', my_col + interval '1 day') - interval '1 day'",
        ),
    ],
)
def test_time_grain_expressions(time_grain: Optional[str], expected: str) -> None:
    """
    Test that time grain expressions generate the expected SQL.
    """
    from superset.db_engine_specs.spark import SparkEngineSpec

    actual = SparkEngineSpec._time_grain_expressions[time_grain].format(col="my_col")
    assert actual == expected
