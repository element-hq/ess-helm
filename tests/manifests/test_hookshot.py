# Copyright 2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only


import random
import string
from urllib.parse import urlsplit

import pyhelm3
import pytest
import yaml


@pytest.mark.parametrize("values_file", ["hookshot-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_invalid_yaml_in_hookshot_additional_fails(values, make_templates):
    values["hookshot"]["additional"] = {"invalid.yaml": {"config": "not yaml"}}

    with pytest.raises(
        pyhelm3.errors.FailedToRenderChartError, match="hookshot.additional\\['invalid.yaml'\\] is invalid:"
    ):
        await make_templates(values)


def return_hookshot_config(templates, filename):
    for template in templates:
        if template["kind"] == "ConfigMap" and "hookshot" in template["metadata"]["name"]:
            synapse_config = template["data"][filename]
            return yaml.safe_load(synapse_config)


@pytest.mark.parametrize("values_file", ["hookshot-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_hookshot_renders_redis_settings(release_name, namespace, templates):
    hookshot_config = return_hookshot_config(templates, "config-override.yaml")

    assert "cache" in hookshot_config, "No cache settings in the Hookshot config"
    assert "redisUri" in hookshot_config["cache"], "No Redis URI in the Hookshot cache config"
    redis_uri = urlsplit(hookshot_config["cache"]["redisUri"])

    assert redis_uri.hostname == f"{release_name}-valkey.{namespace}.svc.cluster.local.", (
        "The Redis settings aren't pointing at the in-chart Valkey"
    )
    assert redis_uri.port == 6379, "The Redis port isn't correct for the in-chart Valkey"
    assert redis_uri.path == "/1", "The Redis DB ID isn't correct for Hookshot"
    assert redis_uri.scheme == "redis", "The in-chart Valkey doesn't run with TLS"
    assert not redis_uri.username, "The in-chart Valkey doesn't run with ACLs"
    assert not redis_uri.password, "The in-chart Valkey doesn't run with authentication"


@pytest.mark.parametrize("values_file", ["hookshot-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_hookshot_always_uses_external_redis_or_valkey_settings(values, namespace, make_templates):
    # Minimal settings
    random_suffix = "".join(random.choices(string.ascii_lowercase, k=10))
    values["hookshot"]["redisOrValkey"] = {"host": "pytest-{{ .Release.Namespace }}-" + random_suffix}
    templates = await make_templates(values)
    hookshot_config = return_hookshot_config(templates, "config-override.yaml")

    assert "cache" in hookshot_config, "No cache settings in the Hookshot config"
    assert "redisUri" in hookshot_config["cache"], "No Redis URI in the Hookshot cache config"
    redis_uri = urlsplit(hookshot_config["cache"]["redisUri"])

    assert redis_uri.hostname == f"pytest-{namespace}-{random_suffix}", (
        "The Redis settings aren't pointing at the configured host after templating"
    )
    assert redis_uri.port == 6379, "The Redis port hasn't defaulted correctly"
    assert redis_uri.path == "/0", "The Redis DB ID hasn't been omitted when omitted in the values"
    assert redis_uri.scheme == "redis", "The Redis TLS settings haven't been omitted when omitted in the values"
    assert not redis_uri.username, "The Redis username hasn't been omitted when omitted in the values"
    assert not redis_uri.password, "The Redis password hasn't been omitted when omitted in the values"

    # With most optional settings added in, we keep username out as password on its own is acceptable
    values["hookshot"]["redisOrValkey"] |= {
        "port": random.randint(1000, 2000),
        "db": random.randint(1, 15),
        "tls": True,
        "password": {"value": "".join(random.choices(string.ascii_lowercase, k=10))},
    }

    templates = await make_templates(values)
    hookshot_config = return_hookshot_config(templates, "config-override.yaml")

    assert "cache" in hookshot_config, "No cache settings in the Hookshot config"
    assert "redisUri" in hookshot_config["cache"], "No Redis URI in the Hookshot cache config"
    redis_uri = urlsplit(hookshot_config["cache"]["redisUri"])
    expected_redis = values["hookshot"]["redisOrValkey"]
    assert redis_uri.hostname == f"pytest-{namespace}-{random_suffix}", (
        "The Redis settings aren't pointing at the configured host after templating"
    )
    assert redis_uri.port == expected_redis["port"], "The Redis port hasn't been configured correctly"
    assert redis_uri.path == f"/{expected_redis['db']}", "The Redis DB ID hasn't been configured correctly"
    assert redis_uri.scheme == "rediss" if expected_redis["tls"] else "redis", (
        "The Redis TLS settings haven't been configured correctly"
    )
    assert not redis_uri.username, "The Redis username hasn't been omitted when omitted in the values"
    assert redis_uri.password == "${HOOKSHOT_REDIS_PASSWORD}", (
        "The Redis password hasn't been configured to be the environment variable for replacing"
    )
    values["hookshot"]["redisOrValkey"] |= {
        "username": "".join(random.choices(string.ascii_lowercase, k=10)),
    }

    templates = await make_templates(values)
    hookshot_config = return_hookshot_config(templates, "config-override.yaml")

    assert "cache" in hookshot_config, "No cache settings in the Hookshot config"
    assert "redisUri" in hookshot_config["cache"], "No Redis URI in the Hookshot cache config"
    redis_uri = urlsplit(hookshot_config["cache"]["redisUri"])
    expected_redis = values["hookshot"]["redisOrValkey"]

    assert redis_uri.username == expected_redis["username"], "The Redis username hasn't been configured correctly"
