# Copyright 2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import pytest

CERT_MANAGER_VALUES_FILE = "matrix-rtc-exposed-services-cert-manager-values.yaml"
TLS_SECRET_VALUES_FILE = "matrix-rtc-exposed-services-tls-values.yaml"


def turn_tls_certificate(templates, release_name):
    matching = [
        template
        for template in templates
        if template["kind"] == "Certificate"
        and template["metadata"]["name"] == f"{release_name}-matrix-rtc-sfu-turn-tls"
    ]
    assert len(matching) == 1, (
        f"Expected exactly one TURN TLS Certificate for {release_name}, found "
        f"{[template['metadata']['name'] for template in templates if template['kind'] == 'Certificate']}"
    )
    return matching[0]


@pytest.mark.parametrize("values_file", [CERT_MANAGER_VALUES_FILE])
@pytest.mark.asyncio_cooperative
async def test_turn_tls_certificate_defaults_to_rsa_3072(release_name, values, make_templates):
    certificate = turn_tls_certificate(await make_templates(values), release_name)

    assert certificate["spec"]["secretName"] == f"{release_name}-turn-tls-certmanager-tls"
    assert certificate["spec"]["privateKey"] == {"algorithm": "RSA", "size": 3072}


@pytest.mark.parametrize("values_file", [CERT_MANAGER_VALUES_FILE])
@pytest.mark.parametrize(
    ("algorithm", "size"),
    [
        ("RSA", 4096),
        ("ECDSA", 384),
    ],
)
@pytest.mark.asyncio_cooperative
async def test_turn_tls_certificate_uses_configured_private_key(release_name, values, make_templates, algorithm, size):
    values["matrixRTC"]["sfu"]["exposedServices"]["turnTLS"]["privateKey"] = {
        "algorithm": algorithm,
        "size": size,
    }

    certificate = turn_tls_certificate(await make_templates(values), release_name)

    assert certificate["spec"]["privateKey"] == {"algorithm": algorithm, "size": size}


@pytest.mark.parametrize("values_file", [CERT_MANAGER_VALUES_FILE])
@pytest.mark.parametrize(
    ("cert_manager", "expected_kind", "expected_name"),
    [
        ({"issuer": "issuer-name"}, "Issuer", "issuer-name"),
        ({"clusterIssuer": "cluster-issuer-name"}, "ClusterIssuer", "cluster-issuer-name"),
    ],
)
@pytest.mark.asyncio_cooperative
async def test_turn_tls_certificate_uses_configured_issuer(
    release_name, values, make_templates, cert_manager, expected_kind, expected_name
):
    values["certManager"] = cert_manager

    certificate = turn_tls_certificate(await make_templates(values), release_name)

    assert certificate["spec"]["issuerRef"]["kind"] == expected_kind
    assert certificate["spec"]["issuerRef"]["name"] == expected_name


@pytest.mark.parametrize("values_file", [TLS_SECRET_VALUES_FILE])
@pytest.mark.asyncio_cooperative
async def test_turn_tls_certificate_not_rendered_with_tls_secret(values, make_templates):
    values["certManager"] = {"issuer": "issuer-name"}

    certificates = [template for template in await make_templates(values) if template["kind"] == "Certificate"]

    assert not certificates, (
        f"Unexpected Certificate when turnTLS.tlsSecret is set: "
        f"{[template['metadata']['name'] for template in certificates]}"
    )
