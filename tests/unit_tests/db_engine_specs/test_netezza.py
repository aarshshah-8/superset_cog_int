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
        (TimeGrain.SECOND, "DATE_TRUNC('second', my_col)"),
        (TimeGrain.MINUTE, "DATE_TRUNC('minute', my_col)"),
        (TimeGrain.HOUR, "DATE_TRUNC('hour', my_col)"),
        (TimeGrain.DAY, "DATE_TRUNC('day', my_col)"),
        (TimeGrain.WEEK, "DATE_TRUNC('week', my_col)"),
        (TimeGrain.MONTH, "DATE_TRUNC('month', my_col)"),
        (TimeGrain.QUARTER, "DATE_TRUNC('quarter', my_col)"),
        (TimeGrain.YEAR, "DATE_TRUNC('year', my_col)"),
    ],
)
def test_time_grain_expressions(time_grain: Optional[str], expected: str) -> None:
    """
    Test that time grain expressions generate the expected SQL.
    """
    from superset.db_engine_specs.netezza import NetezzaEngineSpec

    actual = NetezzaEngineSpec._time_grain_expressions[time_grain].format(col="my_col")
    assert actual == expected
