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


@pytest.mark.parametrize(
    "time_grain,expected",
    [
        (None, "my_col"),
    ],
)
def test_time_grain_expressions(time_grain: Optional[str], expected: str) -> None:
    """
    Test that time grain expressions generate the expected SQL.

    IoTDB does not push time grain transformations down to the database, so
    only the identity (``None``) grain is supported.
    """
    from superset.db_engine_specs.iotdb import IoTDBEngineSpec

    actual = IoTDBEngineSpec._time_grain_expressions[time_grain].format(col="my_col")
    assert actual == expected


def test_time_grain_expressions_only_identity() -> None:
    """
    Guard against accidentally adding unvalidated time grain expressions.
    """
    from superset.db_engine_specs.iotdb import IoTDBEngineSpec

    assert set(IoTDBEngineSpec._time_grain_expressions) == {None}
