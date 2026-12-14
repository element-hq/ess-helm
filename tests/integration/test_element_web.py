# Copyright 2024-2025 New Vector Ltd
# Copyright 2025-2026 Element Creations Ltd
#
# SPDX-License-Identifier: AGPL-3.0-only

import os
import re
from typing import TYPE_CHECKING

import pytest
import semver

from .fixtures import ESSData, User
from .lib.matrix_authentication_service import login_on_mas_page
from .lib.utils import aiohttp_get_json, aiohttp_get_response, value_file_has

# Playwright is optional: it is installed by scripts/setup_playwright_controller.sh. When
# it is missing, the browser tests are skipped by the browser_page fixture.
if TYPE_CHECKING:
    from playwright.async_api import Page


@pytest.mark.skipif(value_file_has("elementWeb.enabled", False), reason="ElementWeb not deployed")
@pytest.mark.asyncio_cooperative
async def test_element_web_can_access_config_json(ingress_ready, generated_data: ESSData, ssl_context):
    await ingress_ready("element-web")

    json_content = await aiohttp_get_json(f"https://element.{generated_data.server_name}/config.json", {}, ssl_context)
    assert "some_key" in json_content
    assert json_content["some_key"]["some_value"] == f"https://test.{generated_data.server_name}"


@pytest.mark.skipif(value_file_has("elementWeb.enabled", False), reason="ElementWeb not deployed")
@pytest.mark.xfail(
    semver.Version.is_valid(os.environ.get("MATRIX_TEST_FROM_REF", ""))
    and semver.VersionInfo.parse(os.environ.get("MATRIX_TEST_FROM_REF", "")).compare("26.12.2") == 0
    and os.environ.get("PYTEST_CI_FIRST_STEP", "") == "1",
    reason="Customising the Element Web headers wasn't possible until after 26.12.2",
)
@pytest.mark.asyncio_cooperative
async def test_element_web_headers_manipulated(ingress_ready, generated_data: ESSData, ssl_context):
    await ingress_ready("element-web")

    async with aiohttp_get_response(
        f"https://element.{generated_data.server_name}/version", {}, ssl_context
    ) as response:
        headers = response.headers
        assert headers["X-Content-Type-Options"] == "nosniff", (
            "The X-Content-Type-Options header wasn't at the chart default"
        )
        assert headers["X-Frame-Options"] == "DENY", (
            "The X-Frame-Options header wasn't changed as per the pytest values"
        )
        assert "Content-Security-Policy" not in headers, (
            "The Content-Security-Policy header wasn't unset as per the pytest values"
        )


@pytest.mark.skipif(value_file_has("elementWeb.enabled", False), reason="ElementWeb not deployed")
@pytest.mark.asyncio_cooperative
async def test_element_web_loads_in_browser(ingress_ready, generated_data: ESSData, browser_page: "Page"):
    from playwright.async_api import expect

    await ingress_ready("element-web")

    await browser_page.goto(f"https://element.{generated_data.server_name}/")

    await expect(browser_page).to_have_title(re.compile("Element"))


@pytest.mark.skipif(value_file_has("elementWeb.enabled", False), reason="ElementWeb not deployed")
@pytest.mark.skipif(value_file_has("matrixAuthenticationService.enabled", False), reason="MAS not deployed")
@pytest.mark.asyncio_cooperative
@pytest.mark.parametrize("users", [[User("browser-element-web-user")]], indirect=True)
async def test_element_web_login_via_mas(
    ingress_ready, generated_data: ESSData, browser_page: "Page", users: list[User]
):
    from playwright.async_api import expect

    await ingress_ready("element-web")
    await ingress_ready("matrix-authentication-service")

    await browser_page.goto(f"https://element.{generated_data.server_name}/")
    await browser_page.get_by_role("button", name="Continue").click()
    await browser_page.wait_for_url(f"https://mas.{generated_data.server_name}/**")

    await login_on_mas_page(browser_page, users[0].name, generated_data.secrets_random)

    await expect(browser_page.get_by_role("heading")).to_contain_text("Continue to Element")
    await browser_page.get_by_role("button", name="Continue").click()

    await browser_page.wait_for_url(f"https://element.{generated_data.server_name}/**")
