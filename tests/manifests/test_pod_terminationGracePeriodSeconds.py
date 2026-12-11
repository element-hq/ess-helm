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
        expected_terminationGracePeriodSeconds = None
        if pod_template_details.deployable_details().name == "matrix-rtc-sfu":
            expected_terminationGracePeriodSeconds = 60 * 60
        elif pod_template_details.deployable_details().name == "postgres":
            expected_terminationGracePeriodSeconds = 60

        if expected_terminationGracePeriodSeconds is not None:
            assert "terminationGracePeriodSeconds" in pod_spec, (
                f"{pod_template_details.manifest_id} doesn't have a terminationGracePeriodSeconds by default"
            )
            termination_grace_period_seconds = pod_spec["terminationGracePeriodSeconds"]
            assert termination_grace_period_seconds == expected_terminationGracePeriodSeconds, (
                f"{pod_template_details.manifest_id} does set the expected terminationGracePeriodSeconds by default"
            )
        else:
            assert "terminationGracePeriodSeconds" not in pod_spec, (
                f"{pod_template_details.manifest_id} sets a default terminationGracePeriodSeconds "
                "rather than using Kubernetes implicit default of 30s"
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
