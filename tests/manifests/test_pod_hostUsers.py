# Copyright 2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import pyhelm3
import pytest

from . import values_files_to_test
from .utils import iterate_pod_template


@pytest.mark.parametrize("values_file", values_files_to_test)
@pytest.mark.asyncio_cooperative
async def test_pod_omits_hostUsers_by_default(templates):
    for details in iterate_pod_template(templates):
        assert "hostUsers" not in details.pod_template["spec"], f"{details.manifest_id} sets hostUsers by default"


@pytest.mark.parametrize("values_file", values_files_to_test)
@pytest.mark.parametrize("host_users", [False, True])
@pytest.mark.asyncio_cooperative
async def test_pod_gets_configured_hostUsers(values, make_templates, host_users):
    values["hostUsers"] = host_users

    for details in iterate_pod_template(await make_templates(values)):
        assert details.pod_template["spec"].get("hostUsers") is host_users, (
            f"{details.manifest_id} should have hostUsers set to {host_users}"
        )


@pytest.mark.parametrize("values_file", values_files_to_test)
@pytest.mark.asyncio_cooperative
async def test_hostUsers_rejects_string(values, make_templates):
    values["hostUsers"] = "false"

    with pytest.raises(pyhelm3.errors.Error, match=r"hostUsers.*boolean"):
        await make_templates(values)
