# Copyright 2025 New Vector Ltd
# Copyright 2025-2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import json

import pyhelm3
import pytest


def return_element_web_file(templates, filename):
    for template in templates:
        if template["kind"] == "ConfigMap" and "element-web" in template["metadata"]["name"]:
            if filename not in template["data"]:
                # It might be in the main ConfigMap or the nginx one
                continue
            return template["data"][filename]
    else:
        raise AssertionError(f"Couldn't find {filename} in any of Element Web's ConfigMaps")


@pytest.mark.parametrize("values_file", ["element-web-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_config_json_override(values, make_templates):
    config_json = json.loads(return_element_web_file(await make_templates(values), "config.json"))
    assert config_json == {
        "bug_report_endpoint_url": "https://rageshakes.element.io/api/submit",
        "default_server_config": {"m.homeserver": {}},
        "map_style_url": "https://api.maptiler.com/maps/streets/style.json?key=fU3vlMsMn4Jb6dnEIFsx",
        "mobile_guide_app_variant": "element",
        "setting_defaults": {
            "urlPreviewsEnabled": True,
        },
    }

    values["elementWeb"]["additional"] = {
        "000-comes-first": json.dumps(
            {
                "bug_report_endpoint_url": "https://other-url",
                "mobile_guide_app_variant": "element-classic",
                "some_key": {"some_subkey": "value"},
                "other_key": {"other_value": "value_second"},
            }
        ),
        "001-comes-second": json.dumps(
            {"some_key": {"some_subkey": "override"}, "again_other_key": {"other_value": "value_third"}}
        ),
    }

    config_json = json.loads(return_element_web_file(await make_templates(values), "config.json"))
    assert config_json == {
        "bug_report_endpoint_url": "https://other-url",
        "default_server_config": {"m.homeserver": {}},
        "map_style_url": "https://api.maptiler.com/maps/streets/style.json?key=fU3vlMsMn4Jb6dnEIFsx",
        "mobile_guide_app_variant": "element-classic",
        "setting_defaults": {
            "urlPreviewsEnabled": True,
        },
        "other_key": {"other_value": "value_second"},
        "some_key": {"some_subkey": "override"},
        "again_other_key": {"other_value": "value_third"},
    }


@pytest.mark.parametrize("values_file", ["element-web-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_additional_config_is_templatable(release_name, values, make_templates):
    values["elementWeb"]["additional"] = {
        "config.json": json.dumps(
            {
                "release-name": "{{ .Release.Name }}",
            }
        )
    }

    config_json = json.loads(return_element_web_file(await make_templates(values), "config.json"))
    assert config_json["release-name"] == release_name


@pytest.mark.parametrize("values_file", ["element-web-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_invalid_json_in_element_web_additional_fails(values, make_templates):
    values["elementWeb"]["additional"] = {"invalid.json": "// not json"}

    with pytest.raises(
        pyhelm3.errors.FailedToRenderChartError, match="elementWeb.additional\\['invalid.json'\\] is invalid:"
    ):
        await make_templates(values)


@pytest.mark.parametrize("values_file", ["element-web-minimal-values.yaml"])
@pytest.mark.asyncio_cooperative
async def test_element_web_can_configure_security_headers(values, make_templates):
    headers_file = return_element_web_file(await make_templates(values), "security_headers.conf")
    add_headers_lines = [line for line in headers_file.splitlines() if line.startswith("add_header")]

    expected_add_header_lines = [
        "add_header Content-Security-Policy \"frame-ancestors 'self'\";",
        'add_header X-Content-Type-Options "nosniff";',
        'add_header X-Frame-Options "SAMEORIGIN";',
        'add_header X-Robots-Tag "noindex, nofollow, noarchive, noimageindex";',
        'add_header X-XSS-Protection "1; mode=block";',
    ]
    assert add_headers_lines == expected_add_header_lines

    # Test that we can unset and modify the headers
    values["elementWeb"]["headers"] = {"Content-Security-Policy": None, "X-Frame-Options": "DENY"}
    headers_file = return_element_web_file(await make_templates(values), "security_headers.conf")
    add_headers_lines = [line for line in headers_file.splitlines() if line.startswith("add_header")]

    expected_add_header_lines = [
        'add_header X-Content-Type-Options "nosniff";',
        'add_header X-Frame-Options "DENY";',
        'add_header X-Robots-Tag "noindex, nofollow, noarchive, noimageindex";',
        'add_header X-XSS-Protection "1; mode=block";',
    ]
    assert add_headers_lines == expected_add_header_lines
