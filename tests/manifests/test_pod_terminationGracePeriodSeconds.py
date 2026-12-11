# Copyright 2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import random

import pytest

from . import DeployableDetails, PropertyType, values_files_to_test
from .utils import (
    iterate_deployables_workload_parts,
    iterate_pod_template,
)


@pytest.mark.parametrize("values_file", values_files_to_test)
@pytest.mark.asyncio_cooperative
async def test_pods_have_sensible_terminationGracePeriodSeconds_by_default(templates):
    for pod_template_details in iterate_pod_template(templates):
        pod_spec = pod_template_details.pod_template["spec"]
        assert "terminationGracePeriodSeconds" in pod_spec, (
            f"{pod_template_details.manifest_id} doesn't have a terminationGracePeriodSeconds by default"
        )
        termination_grace_period_seconds = pod_spec["terminationGracePeriodSeconds"]
        if pod_template_details.deployable_details().name == "matrix-rtc-sfu":
            assert termination_grace_period_seconds == 60 * 60, (
                f"{pod_template_details.manifest_id} does set a default terminationGracePeriodSeconds of 1 hour"
            )
        elif pod_template_details.deployable_details().name == "postgres":
            assert termination_grace_period_seconds == 60, (
                f"{pod_template_details.manifest_id} does set a default terminationGracePeriodSeconds of 1 minute"
            )
        else:
            assert termination_grace_period_seconds == 30, (
                f"{pod_template_details.manifest_id} does set a default terminationGracePeriodSeconds of 30 seconds"
            )


@pytest.mark.parametrize("values_file", values_files_to_test)
@pytest.mark.asyncio_cooperative
async def test_pod_gets_configured_terminationGracePeriodSeconds(values, make_templates, release_name):
    def set_terminationGracePeriodSeconds(deployable_details: DeployableDetails):
        terminationGracePeriodSeconds = random.randint(61, 59 * 60)
        deployable_details.set_helm_values(
            values, PropertyType.TerminationGracePeriodSeconds, terminationGracePeriodSeconds
        )

    iterate_deployables_workload_parts(set_terminationGracePeriodSeconds)
    for pod_template_details in iterate_pod_template(await make_templates(values)):
        pod_spec = pod_template_details.pod_template["spec"]
        assert "terminationGracePeriodSeconds" in pod_spec, (
            f"{pod_template_details.manifest_id} doesn't have a terminationGracePeriodSeconds when configured"
        )

        deployable_details = pod_template_details.deployable_details()
        expected_terminationGracePeriodSeconds = deployable_details.get_helm_values(
            values, PropertyType.TerminationGracePeriodSeconds
        )
        assert pod_spec["terminationGracePeriodSeconds"] == expected_terminationGracePeriodSeconds, (
            f"{pod_template_details.manifest_id} has an unexpected terminationGracePeriodSeconds"
        )
