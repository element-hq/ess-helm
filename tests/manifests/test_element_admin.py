# Copyright 2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import pytest


def element_admin_env(templates, release_name):
    for template in templates:
        if template["kind"] == "Deployment" and template["metadata"]["name"] == f"{release_name}-element-admin":
            container = template["spec"]["template"]["spec"]["containers"][0]
            return {env["name"]: env.get("value") for env in container.get("env", [])}
    raise AssertionError("Deployment/element-admin not found")


@pytest.mark.parametrize("values_file", ["element-admin-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_no_env_without_server_name(release_name, templates):
    assert element_admin_env(templates, release_name) == {}


@pytest.mark.parametrize("values_file", ["element-admin-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_only_server_name_without_synapse_and_mas(release_name, values, make_templates):
    values["serverName"] = "ess.localhost"

    assert element_admin_env(await make_templates(values), release_name) == {"SERVER_NAME": "ess.localhost"}


@pytest.mark.parametrize("values_file", ["example-default-enabled-components-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_api_roots_are_injected(release_name, values, make_templates):
    values["synapse"]["ingress"]["host"] = "matrix.{{ $.Values.serverName }}"
    values["matrixAuthenticationService"]["ingress"]["host"] = "account.{{ $.Values.serverName }}"
    values["elementAdmin"]["extraEnv"] = [{"name": "LOCKED_DOWN", "value": "true"}]

    assert element_admin_env(await make_templates(values), release_name) == {
        "LOCKED_DOWN": "true",
        "MAS_API_ROOT": "https://account.ess.localhost/",
        "SERVER_NAME": "ess.localhost",
        "SYNAPSE_API_ROOT": "https://matrix.ess.localhost/",
    }


@pytest.mark.parametrize("values_file", ["example-default-enabled-components-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_api_roots_of_disabled_components_are_not_injected(release_name, values, make_templates):
    values["synapse"]["enabled"] = False
    values["matrixAuthenticationService"]["enabled"] = False

    assert element_admin_env(await make_templates(values), release_name) == {"SERVER_NAME": "ess.localhost"}
