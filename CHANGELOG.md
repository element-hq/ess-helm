<!--
Copyright 2025 New Vector Ltd
Copyright 2025-2026 Element Creations Ltd

SPDX-License-Identifier: AGPL-3.0-only
-->

<!-- towncrier release notes start -->

# ESS Community Helm Chart 26.12.4 (2026-12-17)

## Security

- Fixes a number of vulnerabilities across server and client components, the highest severity of which is Critical. (#1903)

## Changed

- Upgrade Matrix Authentication Service to v1.31.1.

  Full Changelogs:
  - [v1.31.1](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.31.1)

  (#1903)
- Upgrade Synapse to v1.167.1.

  Full Changelogs:
  - [v1.167.1](https://github.com/element-hq/synapse/blob/release-v1.167/CHANGES.md)

  (#1903)
- Upgrade Element Web to v1.12.38.

  Full Changelogs:
  - [v1.12.38](https://github.com/element-hq/element-web/releases/tag/v1.12.38)

  (#1903)
- Upgrade Hookshot to v7.7.0.

  Full Changelogs:
  - [v7.7.0](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.7.0)

  (#1903)

## Documentation

- Update the Postgres restore instructions to stream the backup directly into `psql` so large dumps no longer need to fit in the pod's `/tmp` volume. (#1893)

## Internal

- Renovate: Group go updates and create PRs out of working hours to avoid to clog-up CI. (#1899)
- matrix-tools: Bump golang to 1.27. (#1901)


# ESS Community Helm Chart 26.12.3 (2026-12-16)

## Added

- Allow any Pod volume source, such as an `emptyDir`, to be used instead of a `PersistentVolumeClaim` with `existingVolume` in `synapse.media.storage`, `hookshot.storage` and `postgres.storage`. (#1831)
- Add support for configuring `terminationGracePeriodSeconds` for all workloads. (#1886)

## Changed

- Upgrade Element Web to v1.12.37.

  Highlights:
  - Add EXIF sanitisers for GIF, bitmap, WEBP & WAV files
  - Add `knock_restricted` join rule support

  Full Changelogs:
  - [v1.12.37](https://github.com/element-hq/element-web/releases/tag/v1.12.37)

  (#1871)
- Change the `terminationGracePeriodSeconds` to 1 hour for the MatrixRTC SFU.

  This gives it time for ongoing calls to finish before forcibly terminating the `Pod`. (#1886)
- Upgrade Valkey Exporter to v1.100.0.

  Full Changelogs:
  - [v1.100.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.100.0)

  (#1889)
- Make it possible to configure the headers returned by Element Web. (#1891)
- Upgrade Element Admin to v0.1.22.

  Highlights:
  - Allow configuring the Synapse and Matrix Authentication Service API roots statically, with the `SYNAPSE_API_ROOT` and `MAS_API_ROOT` environment variables
  - Add a locked down mode, turned on with the `LOCKED_DOWN=true` environment variable, which stops the app from loading resources from arbitrary servers and restricts its Content-Security-Policy
  - Show the problems of an invalid injected configuration on an error page

  Full Changelogs:
  - [v0.1.22](https://github.com/element-hq/element-admin/releases/tag/v0.1.22)

  Element Admin is now given the addresses of Synapse and Matrix Authentication Service when they are deployed by the chart, instead of discovering them.

  (#1892)

## Fixed

- Fix Postgres not using the `PersistentVolumeClaim` configured with `postgres.storage.existingClaim`.

  Previously `<release>-postgres-data` was always mounted, so if `postgres.storage.existingClaim` is set, check which `PersistentVolumeClaim` holds the database before upgrading. (#1831)

## Internal

- CI: Use the most recent playwright docker image matching the python package version, as they can sometimes be out of sync. (#1890)


# ESS Community Helm Chart 26.12.2 (2026-12-10)

## Removed / Breaking Changes

- Removed `matrixRTC.restrictRoomCreationToLocalUsers` setting.

  This was deprecated in ESS Community 26.11.2 and the MatrixRTC Authoriser has removed support for the underlying setting in its latest release. (#1881)

## Changed

- Upgrade Matrix Authentication Service to v1.31.0.

  Highlights:
  - Allow clients to indicate which login methods they want to use

  Full Changelogs:
  - [v1.31.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.31.0)

  (#1875)
- Upgrade Element Admin to v0.1.21.

  Highlights:
  - Fix the app failing to start with an injected configuration
  - Improve the default CSP header

  Full Changelogs:
  - [v0.1.21](https://github.com/element-hq/element-admin/releases/tag/v0.1.21)

  (#1876)
- Upgrade Valkey to v9.2.2.

  Full Changelogs:
  - [v9.2.2](https://github.com/valkey-io/valkey/releases/tag/9.2.2)

  (#1877)
- Upgrade `matrix-tools` to v0.10.10.

  Highlights:
  - Rebuild with Golang v1.26.12

  (#1878)
- Upgrade Synapse to v1.167.0.

  Highlights:
  - Serve the LiveKit endpoints from [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195) by default
  - Fix a bug where an initial `/sync` would sometimes not return the leave

  Full Changelogs:
  - [v1.167.0](https://github.com/element-hq/synapse/blob/release-v1.167/CHANGES.md)

  (#1879)
- Upgrade MatrixRTC authoriser to v0.11.0.

  As per [MSC4595](https://github.com/matrix-org/matrix-spec-proposals/pull/4595), `LIVEKIT_REMOTE_CAN_PUBLISH_HOMESERVERS` now defaults to being empty. This means users of remote servers don't receive the grants required for publishing media any-more unless you configure a custom value in the `LIVEKIT_REMOTE_CAN_PUBLISH_HOMESERVERS` environment variable. The previous default value granted publishing rights to users of any remote server.

  Highlights:
  - Fix support for Redis TLS connections
  - Default `LIVEKIT_REMOTE_CAN_PUBLISH_HOMESERVERS` to empty (no remote server may publish)
  - Embed SBOMs in binaries

  Full Changelogs:
  - [v0.11.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.11.0)

  (#1881)
- Upgrade MatrixRTC SFU to v1.14.0.

  Full Changelogs:
  - [v1.14.0](https://github.com/livekit/livekit/releases/tag/v1.14.0)

  (#1882)


# ESS Community Helm Chart 26.12.1 (2026-12-07)

## Removed / Breaking Changes

- Removed deprecated `{hookshot,matrixRTC.sfu,synapse}.redis` in favour of `{hookshot,matrixRTC.sfu,synapse}.redisOrValkey`.

  These were deprecated in ESS Community 26.9.1 and the replacement introduced. (#1867)

## Changed

- Upgrade Valkey to v9.2.1.

  Full Changelogs
  - [v9.2.0](https://github.com/valkey-io/valkey/releases/tag/9.2.0)
  - [v9.2.1](https://github.com/valkey-io/valkey/releases/tag/9.2.1)

  (#1860)
- Default `cert-manager` managed TLS certificates to RSA 3072 private keys.

  As per https://letsencrypt.org/2026/12/03/crypto-algorithms.
  These can be changed by overriding both the `cert-manager.io/private-key-algorithm` and the `cert-manager.io/private-key-size` annotations on a given `Ingress`. (#1868)
- Allow configuring the `username` for an external Redis or Valkey.

  Set `<component>.redisOrValkey.username` to the desired value.
  `<component>.redisOrValkey.password` without a username is still supported.
  The username will only be rendered if a password is configured. (#1869)

## Internal

- Don't limit the number of open Renovate PRs. (#1859)
- CI: allow the migration tool tests for each Python version to run to completion even if one fails. (#1862)


# ESS Community Helm Chart 26.12.0 (2026-12-02)

## Changed

- Make Redis or Valkey defaults explicit in the Synapse configuration. (#1852)
- Make Redis or Valkey defaults explicit in the MatrixRTC SFU configuration. (#1852)
- Upgrade HAProxy to v3.4.9.

  Full Changelogs:
  - [v3.4.9](https://fossies.org/linux/haproxy/CHANGELOG)

  (#1854)

## Fixed

- Fix Hookshot `openIdOverrides` being incorrectly parented in example values files. (#1846)

## Internal

- Zizmor: correct line numbers of some suppressions. (#1658)
- CI: authenticate the Matrix Authentication Service GraphQL integration test with a Bearer token. (#1845)
- Add manifest tests asserting the state of the Redis or Valkey settings in configuration files. (#1852)


# ESS Community Helm Chart 26.11.4 (2026-11-26)

## Removed / Breaking Changes

- Remove the top-level `redis` key in favour of `valkey`.

  `valkey` was introduced in ESS 26.9.1 and `redis` was deprecated at the same time.

  Please move any values under `redis` to `valkey`, for the most part with the same name.
  `redis.redisExporter` values should move to `valkey.valkeyExporter`. (#1837)

## Changed

- Upgrade Synapse to v1.166.0.

  Highlights:
  - Allow guest user access to `/rtc/transports` and `/rtc/livekit/*`
  - Add experimental support for [MSC4536](https://github.com/matrix-org/matrix-spec-proposals/pull/4536) profiles query endpoint

  Full Changelogs
  - [v1.166.0](https://github.com/element-hq/synapse/blob/release-v1.166/CHANGES.md)

  (#1821)
- Upgrade Matrix Authentication Service to v1.30.0.

  Highlights:
  - Translation updates

  Full Changelogs:
  - [v1.30.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.30.0)

  (#1822)
- Whether inline additional configuration is Helm templated is now configurable.

  `<component>.additional.<name>.templateInlineConfig: {true,false}` can be set to configure whether a given piece of inline additional configuration is Helm templated or not.
  It defaults to `true` but may be set to `false` if, e.g. the configuration contains a Jinja template that would otherwise need escaping.

  This only impacts `<component>.additional.<name>.config` as `<component>.additional.<name>.config{Secret,SecretKey}` are not and can not be Helm templated.

  `elementWeb.additional` and `wellKnownDelegation.additional.{client,server,support}` are unconditionally Helm templated. (#1838)
- Upgrade Valkey Exporter to v1.99.0.

  Full Changelogs
  - [v1.98.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.98.0)
  - [v1.99.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.99.0)

  (#1839)
- Upgrade Element Admin to v0.1.20.

  Highlights:
  - Sign out and show a notice when the server rejects the session
  - Fix compatibility issues with older MAS and Synapse responses

  Full Changelogs:
  - [v0.1.20](https://github.com/element-hq/element-admin/releases/tag/v0.1.20)

  (#1841)

## Documentation

- Document how Well-Known Delegation can be configured. (#1838)


# ESS Community Helm Chart 26.11.3 (2026-11-24)

## Changed

- Upgrade Element Web to v1.12.36.

  Highlights:
  - Take document previews out of labs
  - Improve message retention (labs)
  - Fix Sign in with QR out of band confirmation logic

  Full Changelogs:
  - [v1.12.35](https://github.com/element-hq/element-web/releases/tag/v1.12.35)
  - [v1.12.36](https://github.com/element-hq/element-web/releases/tag/v1.12.36)

  (#1818)


# ESS Community Helm Chart 26.11.2 (2026-11-19)

## Deprecated

- Deprecated `matrixRTC.restrictRoomCreationToLocalUsers`.

  The stable client-server endpoints for MatrixRTC rely on setting up the MatrixRTC authoriser as an application service against a specific homeserver (which ESS requires and configures)
  When using the stable endpoints this setting has no effect.
  Only the legacy endpoints for MatrixRTC, which don't require setting up the MatrixRTC authoriser as an application service, are impacted by this setting
  This setting will be removed in a subsequent release. (#1799)
- Deprecated `ingress.service` and `<component>.ingress.service` in favour of `httpService` and `<component>.httpService`. (#1808)

## Changed

- The inline `config` of `additional` values such as `synapse.additional` is now rendered with Go templates, like `hookshot.additional` already was. This lets you reference values, e.g. `{{ .Values.serverName }}`, in the additional configuration of Synapse, Matrix Authentication Service and Matrix RTC SFU. (#1790)
- Upgrade Hookshot to v7.6.2.

  Highlights:
  - Update dependencies to resolve `GHSA-pqp6-f7wc-6498`.

  Full Changelogs
  - [v7.6.2](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.6.2)

  (#1791)
- Fix `matrixRTC.sfu.{redis,redisOrValkey}.tls` not being respected. (#1793)
- Upgrade Postgres to 17.12.

  Full Changelogs:
  - [17.12](https://www.postgresql.org/about/news/postgresql-187-1712-1616-1520-1425-and-19-rc-2-released-3442/)

  (#1798)
- Upgrade MatrixRTC Authoriser to v0.10.0.

  Highlights:
  - Add stable [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195) client-server endpoints and identifiers
  - Allow control over which federated homeservers may have their users publish tokens on the SFU via `LIVEKIT_REMOTE_CAN_PUBLISH_HOMESERVERS` (defaults to allowing)
  - Allow control over whether users can update their own participant metadata via `LIVEKIT_CAN_UPDATE_OWN_METADATA` (defaults to disallowing)

  Full Changelogs
  - [v0.10.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.10.0)

  (#1799)
- Return a Matrix formatted JSON error when using the wrong method against well-known Matrix endpoints. (#1803)
- Upgrade `matrix-tools` to v0.10.9.

  Highlights:
  - Refresh dependencies
  - Allow accepting of `syn2mas` warnings

  (#1805, #1819)
- matrix-rtc: Rename workloads to `<release_name>-matrix-rtc-authorisation` from `<release_name>-matrix-rtc-authorisation-service`. Labels are unchanged. (#1806)
- Component Services default to `httpService` and `<component>.httpService`. Precedence is `<component>.httpService`, then `<component>.ingress.service`, then `ingress.service`, then the global `httpService`.

  Renamed template variable "element-io.ess-library.ingress-service.annotations" to "element-io.ess-library.http-service.annotations". Exposed Service specs render through "element-io.ess-library.ingress-service.spec". Component Service specs render through "element-io.ess-library.http-service.spec". (#1808)
- Upgrade Postgres Exporter to v0.21.1.

  Full Changelogs
  - [v0.21.0](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.21.0)
  - [v0.21.1](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.21.1)

  (#1820)
- Split the MatrixRTC authoriser appservice out to using a distinct `Service`.

  This allows it to set `spec.publishNotReadyAddress: true`.

  For deployments providing their own registration file via `matrixRTC.appserviceRegistration.{value,secret+secretKey}` the `io.element.msc4512.proxy_url` key should be updated to be `http://{{ $.Release.Name }}-matrix-rtc-authorisation-as.{{ $.Release.Namespace }}.svc.{{ $.Values.clusterDomain }}:8080`. (#1825)
- Upgrade Valkey to 9.1.4.

  Full Changelogs:
  - [v9.1.4](https://github.com/valkey-io/valkey/releases/tag/9.1.4)

  (#1826)
- Upgrade HAProxy to v3.4.8.

  Full Changelogs:
  - [v3.4.8](https://fossies.org/linux/haproxy/CHANGELOG)

  (#1827)
- Upgrade Element Admin to v0.1.19.

  Highlights:
  - Check ESS Pro releases against the ESS Pro release notes feed
  - Upgrade base image to Nginx 1.31.9

  Full Changelogs:
  - [v0.1.19](https://github.com/element-hq/element-admin/releases/tag/v0.1.19)

  (#1828)

## Fixed

- Add `matrixAuthenticationService.syn2mas.acceptWarnings` so syn2mas preflight warnings, such as guest accounts or non-email third-party identifiers, can proceed with dry-run and real migrations. Warnings stay fatal by default. (#1788)
- Fix Synapse not restarting if Hookshot or MatrixRTC authoriser have their appservice registration changed. (#1825)
- Fix Hookshot and MatrixRTC authoriser not restarting if their appservice registration changes. (#1825)

## Internal

- CI: retry user registration in integration tests if a 400 is received. (#1798)
- CI: retry HTTP 429, 500 and 503 by default. (#1798)
- CI: Fix `yq` must `split-expr` in the target directory directly. (#1800)
- Renovate: enable lock file maintenance.

  This should impact `uv.lock` and `go.sum`. (#1810)
- Pin playwright to a specific version as container images aren't released entirely in sync. (#1813)
- CI: automatically set `BUILD_MATRIX_TOOLS=1` on the integration tests for PRs from forks. (#1814)
- CI: increase Matrix Authentication Service login rate-limits so that Playwright tests aren't throttled. (#1823)
- CI: fix caching on `matrix-tools` `actions/setup-go` steps. (#1824)
- CI: fix `matrix-tools` rendering test intermittently failing. (#1824)
- CI: assert that all appservices have a distinct `Service` setup in a consistent manner. (#1825)


# ESS Community Helm Chart 26.11.1 (2026-11-11)

## Added

- Add support for `extraObjects` to render arbitrary additional resources into the cluster.

  e.g.
  ```yaml
  extraObjects:
    onlyString: |
      apiVersion: v1
      kind: ConfigMap
      metadata:
        name: {{ $.Release.Name }}-extra
        namespace: {{ $.Release.Namespace }}
        labels:
          {{- include "element-io.ess-library.labels.common" (dict "root" $ "context" .) | nindent 4 }}
      data:
        foo: bar

    listOfStrings:
    - |
      apiVersion: v1
      kind: LimitRange
      metadata:
        name: {{ $.Release.Name }}-limits
        namespace: {{ $.Release.Namespace }}
      spec:
        limits:
        - default:
            cpu: 2
          defaultRequest:
            cpu: 2
          type: Container
    - |
      apiVersion: v1
      kind: ResourceQuota
      metadata:
        name: {{ $.Release.Name }}-limits
        namespace: {{ $.Release.Namespace }}
      spec:
        hard:
          requests.cpu: "1"
          requests.memory: 1Gi
          limits.cpu: "2"
          limits.memory: 2Gi
  ```

  Would render a `ConfigMap`, a `LimitRange` and a `ResourceQuota` into the same `Namespace` as the ESS installation, with the same release name prefix. (#1763)

## Changed

- Stabilise support for [`MSC4452`](https://github.com/matrix-org/matrix-spec-proposals/pull/4452). (#1662)
- Upgrade Element Web to v1.12.34.

  Highlights:
  - Persist active filter selection in the room list
  - Add a softer reset warning screen if the user has no encrypted chats

  Full Changelogs
  - [v1.12.34](https://github.com/element-hq/element-web/releases/tag/v1.12.34)

  (#1759)
- Upgrade Synapse to v1.165.0.

  Highlights:
  - Add stable support for `/rtc/transports` and copy `m.rtc.slot` state events during room upgrades as per [`MSC4143`](https://github.com/matrix-org/matrix-spec-proposals/pull/4143) and [`MSC4195`](https://github.com/matrix-org/matrix-spec-proposals/pull/4195)
  - Add initial, experimental support for server-wide announcement rooms

  Full Changelogs:
  - [v1.165.0](https://github.com/element-hq/synapse/blob/release-v1.165/CHANGES.md)

  (#1770)
- Reduce the default `haproxy.hardStopAfter` value from `25s` to `10s`.

  `haproxy.grace` + `haproxy.hardStopAfter` should be under the default `terminationGracePeriodSeconds` of `30s`. (#1778)
- Upgrade Redis Exporter to v1.97.0.

  Full Changelogs
  - [v1.97.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.97.0)

  (#1779)
- Upgrade `matrix-tools` to `0.10.6`.

  Highlights:
  - Update dependencies

  (#1780)
- Upgrade Matrix Authentication Service to v1.29.0.

  Highlights:
  - Fix next and back buttons on device lists not working as expected
  - Stop reporting handled and duplicated errors to Sentry

  Full Changelogs:
  - [v1.29.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.29.0)

  (#1781)
- Upgrade Hookshot to v7.6.1.

  Highlights:
  - Fix generic webhook connections being lost after restart
  - Fix the "Show URL previews on messages" setting not being saved for Jira and OpenProject connections

  Full Changelogs:
  - [v7.6.1](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.6.1)

  (#1785)
- Upgrade `matrix-tools` to v0.10.7.

  Highlights:
  - Refresh dependencies

  (#1786)

## Fixed

- Allow image tags containing digests without producing invalid Kubernetes version labels. (#1691)
- Ensure the HAProxy health check endpoints start failing when the process is stopping. (#1778)

## Internal

- Renovate: create the dependency dashboard issue. (#1755)
- Remove unexpected `\u00A0` characters from the repository. (#1758)
- CI: ensure all GitHub actions are pinned by a full version rather than a floating major version. (#1765)
- Renovate: run `go mod tidy` and update import paths for major upgrades when upgrading modules. (#1766)
- CI: don't mark the integration tests as failures in PRs if there's no integration tests to run. (#1773)
- CI: run all manifest and integration tests if various infrastructure files change. (#1774, #1780)
- CI: run with Python 3.15. (#1775)


# ESS Community Helm Chart 26.11.0 (2026-11-03)

## Changed

- Centralize component exposure paths in `inboundTrafficHandler.paths` helpers and render Ingress manifests from that shared list. (#1694)
- Matrix RTC Authorization Service: Wait for Synapse to be up before starting up. (#1751)
- Update Synapse to v1.164.2.

  Highlights:
   - Restore the unstable MSC2965 `/auth_metadata` endpoint, which Element X clients still request after upgrading from Synapse 1.162 or earlier, causing them to fail to refresh their access token.

   Changelogs:
   - [v1.164.2](https://github.com/element-hq/synapse/blob/release-v1.164/CHANGES.md#synapse-11642-2026-11-02) (#1752)

## Fixed

- Fix instances of Element Web and MatrixRTC SFU URLs not being properly templated. (#1694)


# ESS Community Helm Chart 26.10.4 (2026-10-29)

## Security

- Upgrade Hookshot to v7.6.0.

  Highlights:
  - Serve the compiled OpenProject `element-web` module in Docker under `/modules/v1/static/openproject.js`.
  - Update `matrix-bot-sdk` / `matrix-appservice-bridge` to latest versions.
  - Update `rustls-webpki` and `webpki-root-certs` to stop trusting compromised eMudhra intermediate certificates
    (`RUSTSEC-2026-0382`, `RUSTSEC-2026-0383`).
  - Update the base Node.js images to address the following high/medium/low CVE's `CVE-2026-105482`,
    `CVE-2026-105483`, `CVE-2026-106069`, `CVE-2026-111497`, `CVE-2026-105481`, `CVE-2026-106072`, `CVE-2026-106074`,
    `CVE-2026-106070`, `CVE-2026-106071` and `CVE-2026-106073`.

  (#1734)
- Upgrade Valkey to 9.1.3.

  Highlights:
  - `GHSA-f4q9-j22m-xqq9`: Fix a heap buffer overflow in cluster Pub/Sub message construction that could allow an authenticated client to potentially execute arbitrary code by publishing an oversized message

  (#1735)
- Upgrade Synapse to v1.164.1.

  Highlights:
  - Bump pillow to 13.0.0 to address critical security vulnerabilities.
  - Bump msgpack to 1.2.4 to address `GHSA-j586-36cw-2gc2`

  Full Changelogs:
  - [v1.163.2](https://github.com/element-hq/synapse/blob/release-v1.163/CHANGES.md)
  - [v1.164.0](https://github.com/element-hq/synapse/blob/release-v1.164/CHANGES.md)
  - [v1.164.1](https://github.com/element-hq/synapse/blob/release-v1.164/CHANGES.md)

  (#1742, #1745)

## Changed

- Upgrade MatrixRTC SFU to v1.13.11.

  Full Changelogs:
  - [v1.13.11](https://github.com/livekit/livekit/releases/tag/v1.13.11)

  (#1733)
- Upgrade Redis Exporter to v1.96.0.

  Full Changelogs:
  - [v1.95.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.95.0)
  - [v1.96.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.96.0)

  (#1736)
- Upgrade Element Web to v1.12.33.

  Highlights:
  - Don't allow to skip device verification by default
  - Feed thread replies to widgets

  Full Changelogs:
  - [v1.12.33](https://github.com/element-hq/element-web/releases/tag/v1.12.33)

  (#1740)
- Upgrade Synapse to v1.164.1.

  Highlights:
  - Advertise support for Matrix v1.17
  - Require authentication for the [MSC4140](https://github.com/matrix-org/matrix-spec-proposals/pull/4140) delayed event management endpoints, restrict them to the requesting user's own delayed events, and allow guests to use them
  - Add the `m.preview_url` capability (stabilizes support for [MSC4452](https://github.com/matrix-org/matrix-spec-proposals/pull/4452))

  Full Changelogs:
  - [v1.163.2](https://github.com/element-hq/synapse/blob/release-v1.163/CHANGES.md)
  - [v1.164.0](https://github.com/element-hq/synapse/blob/release-v1.164/CHANGES.md)
  - [v1.164.1](https://github.com/element-hq/synapse/blob/release-v1.164/CHANGES.md)

  (#1742, #1745)
- Upgrade Matrix Authentication Service to v1.28.0.

  Highlights:
  - Interactive feedback for username availability in the registration form
  - Handle concurrent registrations of identical public clients

  Full Changelogs:
  - [v1.28.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.28.0)

  (#1743)

## Internal

- CI: The manifests workflow now only runs pytest against the CI values files with a dyff in their rendered manifests. The tests that don't depend on a values file, e.g. the test infrastructure tests, always run. (#1720)
- CI: In PR, only run manifests & integration tests when their relevant values files have changed. (#1721, #1739)
- CI: Update `actionlint` to 1.7.12 and make sure renovate is able to update it in the future. (#1738)
- CI: Use new `$/` github actions syntax for local composite actions. (#1738)


# ESS Community Helm Chart 26.10.3 (2026-10-23)

## Changed

- The `values.schema.json` compilation now uses `$defs` and `$ref` instead of inlining every referenced sub-schema. (#1693)
- Allow configuration of `matrix-tools` `initContainer` resources independently of the component they're being used for.

  * `matrixTools.resources.renderConfig` for all `render-config` `initContainers`
  * `matrixTools.resources.tcpWait` for all `initContainers` that wait for Postgres or Redis/Valkey

  (#1711)
- Upgrade Element Admin to v0.1.18.

  Highlights:
  - Upgrade base image to `nginx-unprivileged` v1.31.7
  - Use the stable endpoint for discovering the authentication server metadata

  Full Changelogs:
  - [v0.1.17](https://github.com/element-hq/element-admin/releases/tag/v0.1.17)
  - [v0.1.18](https://github.com/element-hq/element-admin/releases/tag/v0.1.18)

  (#1712, #1730)
- Upgrade `matrix-tools` to v0.10.5.

  Highlights:
  - Refresh dependencies and base-image

  (#1713)
- Components depending on Redis or Valkey now wait for it to be up using `tcpwait` matrix-tools command. (#1714, #1720)
- Allow configuration of `matrix-tools` `initContainer` resources independently of the component they're being used for.

  * `matrixTools.resources.renderConfig` for all `render-config` `initContainers`
  * `matrixTools.resources.tcpWait` for all `initContainers` that wait for Postgres

  (#1720)
- Upgrade Synapse to v1.163.1.

  Highlights:
  - Update certificate authorities trust stores

  Full Changelogs:
  - [v1.163.1](https://github.com/element-hq/synapse/blob/release-v1.163/CHANGES.md)

  (#1728)
- Upgrade Matrix Authentication Service to v1.27.1.

  Highlights:
  - Update certificate authorities trust stores

  Full Changelogs
  - [v1.27.1](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.27.1)

  (#1729)

## Internal

- CI: Implement a helper function to actively wait for chart resources in order to Helm v4 flakes. (#1687)
- CI: Replace `pytest-kubernetes` `Kubectl` exec and wait with `lightkube` `AsyncClient` exec and wait to profit from native async semantics. (#1689)
- CI: Retry using curl instead of kubernetes container restarts. (#1695)
- CI: Check a release's Deployments, StatefulSets and CRDs concurrently and allow up to 5 minutes for them to become ready, instead of 1 minute for its CRDs. (#1696)
- Exclude `renovate[bot]` from changelog and copyright headers workflow jobs. (#1699)
- CI: Do not rollback k3d on setup failure, in order to get container logs. (#1702)
- Don't manage `values.yaml` with Renovate as we assemble it from fragments. (#1707)
- CI: Build matrix-tools on every pytest CI run. (#1708, #1709)
- CI: Split manifests and integration tests in 2 distinct workflow. (#1715)
- CI: Validate that components depending on postgres have a `db-wait` init container. (#1717)
- CI: Maintain go version for matrix-tools using renovate. (#1726)


# ESS Community Helm Chart 26.10.2 (2026-10-16)

## Changed

- HAProxy: Configure `grace` and `hard-stop-after` to avoid routing errors to terminated haproxy pods. (#1672)
- Add `preStop` configuration to all non-singleton containers to sleep on shutdown, to avoid routing errors to terminated pods. (#1672, #1683)
- MatrixRTC: exposed `Services`' `ipFamilyPolicy` now follows `networking.ipFamily` (`ipv4`, `ipv6` or `dual-stack`) by default.

  This can be overridden on a per exposed `Service` basis by explicitly setting `ipFamilyPolicy` on it.

  `ipFamilies` is also now configurable on a per exposed `Service` basis. It defaults to unset (as before) and so allows the cluster to maintain it (#1677)
- Upgrade Element Web to v1.12.32.

  Highlights:
  - Remove support for NEB starter links in messages. Fixes GHSA-x2rg-2g77-mx2w
  - Remove support for guest_access_token & guest_user_id. Fixes GHSA-c88w-7h6p-27xr

  Full Changelogs:
  - [v1.12.32](https://github.com/element-hq/element-web/releases/tag/v1.12.32)

  (#1686)

## Internal

- CI: Wait actively for CRDs & Deployments of `prometheus-operator-crds` and `cert-manager` charts to avoid Helm v4 flakes. (#1678)
- CI: Optimize pod affinity tests to reduce the number of rendering needed to verify it. (#1679)
- CI: Use k3d 5.9.0 and update kubernetes tested version to 1.35+. (#1685)


# ESS Community Helm Chart 26.10.1 (2026-10-15)

## Removed / Breaking Changes

- MatrixRTC deployments with an external SFU now need to set `matrixRTC.sfu.url` to the web sockets URL of their SFU.

  This replaces setting `matrixRTC.extraEnv` with an entry for `LIVEKIT_URL`. (#1664)

## Changed

- Change permissions of mounted ConfigMaps and Secrets to deny Read-Write access from others, and only give Read access to owners and groups. (#1573, #1673)
- Upgrade Element Web to v1.12.31.

  Highlights:
  - Add a Markdown viewer for `.md` attachments in the right panel
  - Add PDF viewer zoom buttons
  - Offer 'Sign out' on the verification page instead of 'Remove this device'

  Full Changelogs:
  - [v1.12.31](https://github.com/element-hq/element-web/releases/tag/v1.12.31)

  (#1659)
- Upgrade Synapse to v1.163.0.

  Highlights:
  - Advertise support for Matrix v1.14 and v1.15
  - Add push rules for [MSC4075](https://github.com/matrix-org/matrix-spec-proposals/pull/4075): MatrixRTC invites and notifications

  Full Changelogs:
  - [v1.163.0](https://github.com/element-hq/synapse/blob/release-v1.163/CHANGES.md)

  (#1660)
- Upgrade Matrix Authentication Service to v1.27.0.

  Highlights:
  - Allow password reset while signed in
  - Remember which username was chosen when doing a registration through a social-login provider

  Full Changelogs:
  - [v1.27.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.27.0)

  (#1661)
- Configure Synapse with the MatrixRTC SFU URL if MatrixRTC is enabled. (#1664)
- Upgrade Element Admin to v0.1.16.

  Highlights:
  - Retry transient failures during login discovery

  Full Changelogs:
  - [v0.1.16](https://github.com/element-hq/element-admin/releases/tag/v0.1.16)

  (#1665)
- Hookshot registration files provided as Helm values are now templated. (#1666)
- Upgrade MatrixRTC authoriser to v0.9.0.

  Highlights:
  - Verify room membership on the standalone endpoints when `matrixRTC.restrictRoomCreationToLocalUsers: true`

  Full Changelogs:
  - [v0.9.0](https://call.pro.element.io/room/#/aa24a25d2e?roomId=!JinRWHoQHYpRDDTGcn:spa.pro.element.io&password=ae9fe21de9014d05b6c34166e4152ddf)

  (#1667)
- Upgrade to `matrix-tools` 0.10.4.

  Highlights:
  - Refresh dependencies

  (#1670)
- Upgrade MatrixRTC SFU to v1.13.10.

  Full Changelogs:
  - [v1.13.10](https://github.com/livekit/livekit/releases/tag/v1.13.10)

  (#1671)
- Upgrade HAProxy to v3.4.7. (#1674)
- Upgrade Valkey Exporter to v1.94.0.

  Full Changelogs
  - [v1.93.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.93.0)
  - [v1.94.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.94.0)

  (#1675)

## Internal

- Create a room and join it before requesting a token from `/sfu/get` in the integration tests. (#1663)
- CI: Increase Synapse logins rate limits. (#1668)
- CI: test that references in `Services` are fully-qualified. (#1669)


# ESS Community Helm Chart 26.10.0 (2026-10-09)

## Removed / Breaking Changes

- `serverName` is now required when `matrixRTC.enabled=true`, as the MatrixRTC Authorisation Service always runs as an application service.

  If `initSecrets` is disabled, `matrixRTC.appserviceRegistration` must now be provided. (#1626)

## Changed

- Run the MatrixRTC Authorisation Service as an application service so that it can authenticate to Synapse on behalf of users, e.g. to manage their MSC4140 delayed leave events.

  When Synapse is deployed by the chart, the registration is generated by `initSecrets` and loaded by Synapse, which also gets the `msc4502_enabled` and `msc4512_enabled` experimental features.

  When Synapse is not deployed by the chart, the registration is also generated. Your homeserver must then load it, e.g. copied from the generated Secret. (#1626)
- Upgrade Element Admin to v0.1.15.

  Highlights:
  - Bump base image

  Full Changelogs:
  - [v0.1.15](https://github.com/element-hq/element-admin/releases/tag/v0.1.15)

  (#1632)
- Use specific minor version for Postgres container image. (#1634)
- Use specific patch version for Valkey container image. (#1634)
- Use specific patch version for HAProxy container image. (#1634)
- Remove obsolete `feature_new_room_decoration_ui` setting from Element Web. (#1639)
- Upgrade MatrixRTC SFU to v1.13.9.

  Full Changelogs:
  - [v1.13.8](https://github.com/livekit/livekit/releases/tag/v1.13.8)
  - [v1.13.9](https://github.com/livekit/livekit/releases/tag/v1.13.9)

  (#1641)
- Route Synapse's `/auth_metadata` endpoint to the `client-reader` worker so that clients can refresh tokens while the main Synapse process is unavailable. (#1644)
- Upgrade MatrixRTC Authoriser to v0.8.0.

  Highlights:
  - Update the Client-Server and Server-Server `/get_token` endpoints to the latest MSC4195 format, replacing the `member` object with a flat `member_id` parameter
  - Remove the deprecated `delay_timeout` parameter from the Client-Server `/delegate_delayed_leave` endpoint. The service now looks up the delay itself
  - Validate the OpenID response in the deprecated `/get_token` and `/sfu/get` endpoints

  Full Changelogs
  - [v0.8.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.8.0)

  (#1645)

## Fixed

- Fix the Matrix RTC SFU's multiplexed UDP port being exposed as TCP when using `HostPort`. (#1633)

## Internal

- Introduce basic end-to-end playwright tests. (#1636, #1647, #1651, #1652, #1654)
- CI: Fix flakes when uploading media. (#1637)
- CI: Export `kubectl top pods` command result to exported logs. (#1640, #1642)
- CI: Export the docker containers attached to the k3d network and their logs, and skip with a warning k3d steps if k3d is not running. (#1646)
- CI: Implement a hack workaround of `asyncio-cooperative` hiding fixture errors. (#1650)


# ESS Community Helm Chart 26.9.4 (2026-09-30)

## Changed

- Upgrade Synapse to v1.162.0.

  Highlights:
  - Raise default room version to "12"
  - Fix flawed `MSC4311` partial implementation introduced in Synapse v1.136.0 for invites/knocks: client-side API's like `/sync` use stripped state events and we now send full PDUs on the federation-side
  - Add a rate limit on the client profile lookup endpoints, configurable via `rc_profile`

  Full Changelogs:
  - [v1.162.0](https://github.com/element-hq/synapse/blob/release-v1.162/CHANGES.md)

  (#1614)
- Upgrade Matrix Authentication Service to v1.26.0.

  Highlights:
  - Rate limit device code link attempts
  - Show the reason on the policy violation page for admin scopes and disallowed clients
  - Add [MSC4198](https://github.com/matrix-org/matrix-spec-proposals/pull/4198) `login_hint_types_supported` discovery metadata

  Full Changelogs:
  - [v1.26.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.26.0)

  (#1615)
- Upgrade Element Web to v1.12.30.

  Highlights:
  - Room list: improve performance
  - Handle `M_INVITE_BLOCKED` when an invite is rejected
  - Remove legacy Module & Customisation API

  Full Changelogs:
  - [v1.12.30](https://github.com/element-hq/element-web/releases/tag/v1.12.30)

  (#1616)
- Upgrade Redis/Valkey Exporter to v1.92.1.

  Full Changelogs:
  - [v1.92.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.92.0)
  - [v1.92.1](https://github.com/oliver006/redis_exporter/releases/tag/v1.92.1)

  (#1617)
- Use a distinct `Service` for Hookshot's app service port.

  This allows restricting of `Service.spec.publishNotReadyAddresses: true` to just the app service traffic. (#1622)

## Documentation

- Add FAQ section to the README. (#1613)

## Internal

- Use released `pyhelm3` dependency rather than our fork. (#1612)
- CI: support room v12 in Hookshot integration tests. (#1620)
- CI: Fix usage of methods not available before python 3.14. (#1623)


# ESS Community Helm Chart 26.9.3 (2026-09-22)

## Added

- Add the ability to configure `dnsConfig` on components that make outbound requests. (#1604)
- Allow configuration of a global `nodeSelector`.

  The existing per-component `nodeSelector` values take precedence if configured and the two are not merged.

  This allows administrators to set a common, default `nodeSelector` rather than having to reconfigure it in every component. (#1605)

## Changed

- Upgrade Matrix Authentication Service to v1.25.1.

  Highlights:
  - Return `M_APPSERVICE_LOGIN_UNSUPPORTED` for `m.login.application_service` logins
  - Fix template rendering errors when no `state` parameter given or an empty `code` field

  Full Changelogs:
  - [v1.25.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.25.0)
  - [v1.25.1](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.25.1)

  (#1581)
- Allow Hookshot with encryption to be started up with Matrix Authentication Service.

  This is still an *experimental* configuration. (#1594)
- Ensure registration files match the template when running `initSecrets`. (#1602)
- Upgrade Element Admin to v0.1.14.

  Highlights:
  - Fix the personal token expiry display and the expiry input
  - Fix scheduled room deletion timestamp display

  Full Changelogs:
  - [v0.1.14](https://github.com/element-hq/element-admin/releases/tag/v0.1.14)

  (#1606)
- Upgrade Element Web to v1.12.29.

  Highlights:
  - Update modules in container image

  Full Changelogs
  - [v1.12.29](https://github.com/element-hq/element-web/releases/tag/v1.12.29)

  (#1607)
- Upgrade Hookshot to v7.5.0.

  Highlights:
  - Fix compatibility with Synapse v1.161.0 / stable `MSC3202` support

  Full Changelogs:
  - [v7.5.0](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.5.0)

  (#1608)

## Internal

- CI: test Hookshot with Matrix Authentication and encryption turned on (experimental, default disabled). (#1594)
- CI: timeout uploading integration test logs after 5 minutes. (#1600)
- CI: unpin Helm in the manifest tests. (#1603)


# ESS Community Helm Chart 26.9.2 (2026-09-17)

## Added

- Add the ability to configure `dnsPolicy` on components that make outbound requests. (#1575)

## Changed

- Allow configuration of `hostAliases` on the MatrixRTC SFU.

  It now makes outbound requests to Redis and the MatrixRTC authoriser. (#1574)
- Unify `hostAliases` handling in supported components. (#1574)
- Default the MatrixRTC SFU to `dnsPolicy: ClusterFirstWithHostNet` when running with `hostNetwork: true`. (#1575)
- Update Synapse to v1.161.0.

  Highlights:
  - [MSC4140: Cancellable delayed events](https://github.com/matrix-org/matrix-spec-proposals/pull/4140): Add an endpoint for getting a single delayed event
  - Add experimental support for letting application services proxy namespaces in the C-S and S-S API as per [MSC4512](https://github.com/matrix-org/matrix-spec-proposals/pull/4512)
  - Add experimental support for sending federation requests from application services as per [MSC4512](https://github.com/matrix-org/matrix-spec-proposals/pull/4512)
  - Add a config option that limits the time period in which local users can redact their own messages

  Full Changelogs:
  - [v1.161.0](https://github.com/element-hq/synapse/blob/release-v1.161/CHANGES.md)

  (#1580)
- Upgrade Element Web to v1.12.28.

  Highlights:
  - Fix [`GHSA-wqmv-r2qj-2j9p`](https://github.com/element-hq/element-web/security/advisories/GHSA-wqmv-r2qj-2j9p)
  - Room list: add an Invites section
  - Room list: add a People section
  - Add user status in timeline pills
  - Add a wait for first sync before showing the Home screen

  Full Changelogs:
  - [v1.12.28](https://github.com/element-hq/element-web/releases/tag/v1.12.28)

  (#1582)
- Validate that the in-chart Synapse is enabled if `syn2mas` has been enabled. (#1583)
- Improve the clarity of the deployment markers logic. (#1583)
- Allow the `syn2mas` migration process to stay in stage 2 for multiple deployments.

  The actual `syn2mas` Helm hooks will keep running but will not doing anything until `matrixAuthenticationService.syn2mas.enabled: false` and the migration is finalised. (#1584)
- Always run a `syn2mas migrate --dry-run` before doing a real migration.

  We also move the `syn2mas check` under `matrix-tools` control too so that we can skip it in the next commit. (#1584)
- Upgrade MatrixRTC Authoriser to v0.7.0.

  Highlights:
  - Rewrite in Rust to improve the service's resource footprint and simplifies future changes
  - Check the user rather than the server room membership in the federation `/get_token` endpoint

  Full Changelogs
  - [v0.7.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.7.0)

  (#1585)
- Extend MatrixRTC Redis support to include an external Redis/Valkey with `matrixRTC.redisOrValkey`.

  Unlike with other components configuring via `matrixRTC.redis` is not supported as `<component>.redis` is deprecated.

  If both the MatrixRTC Authoriser and SFU are configured with an external Redis/Valkey, the in-chart Valkey is not constructed for the purposes of MatrixRTC (it may still be constructed for Synapse and/or Hookshot). (#1586)
- Always use HTTPS when redirecting to Element Web from unknown paths on `serverName`. (#1589)
- Upgrade MatrixRTC SFU to v1.13.7.

  Full Changelogs:
  - [v1.13.7](https://github.com/livekit/livekit/releases/tag/v1.13.7)

  (#1590)
- Upgrade Redis Exporter to v1.91.1.

  Full Changelogs:
  - [v1.91.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.91.0)
  - [v1.91.1](https://github.com/oliver006/redis_exporter/releases/tag/v1.91.1)

  (#1591)

## Fixed

- Fix `${thing}` within an environment variable that is used as a replacement not being preserved. (#1579)

## Internal

- CI: run the `syn2mas` integration test in the 2nd phase only rather than the 1st phase only.

  Running it in the 1st phase only means that we're actually testing the old version of the chart. (#1584)
- CI: upload integration test logs on successful runs too. (#1592)
- Keep integration test logs for 3 days. (#1592)


# ESS Community Helm Chart 26.9.1 (2026-09-04)

## Deprecated

- Synapse: Drop `synapse.ephemeralStorages.media` as non-media processes now mount the media store in `/tmp`. (#1566)

## Changed

- Change the Redis `Deployment` to be a `StatefulSet` after the Valkey migration. (#1368)
- Replace Redis with Valkey.

  The `redis` key at the top-level in the values file is deprecated.
  It is replaced by the top-level `valkey` key.
  The schema is identical apart from `redis.redisExporter` which is replaced by `valkey.valkeyExporter`.

  Values from `redis` are merged into `valkey` to control deployment of Valkey

  The top-level `redis` key will be removed in a later release and any user set values under `redis` should be moved to `valkey`.

  The external Redis keys in `hookshot`, `synapse` and `matrixRTC.sfu` have replacements for `redis` in the form of `redisOrValkey`.
  Values from `{hookshot,synapse,matrixRTC.sfu}.redis` should be move to `{hookshot,synapse,matrixRTC.sfu}.redisOrValkey`.
  `{hookshot,synapse,matrixRTC.sfu}.redis` will be removed in a later release. (#1368, #1558, #1559, #1561, #1562, #1563)
- Upgrade Synapse to v1.160.0.

  Highlights:
  - Add optional support for [MSC4262: Profile Updates for Sliding Sync](https://github.com/matrix-org/matrix-spec-proposals/pull/4262)
  - Fix a bug where stream positions (presence, to-device message, etc.) could stop being sent to clients
  - Speed up the conversion of device list changes into outbound federation pokes

  Full Changelogs:
  - [v1.160.0](https://github.com/element-hq/synapse/blob/release-v1.160/CHANGES.md)

  (#1532)
- Switch Matrix Authentication Service to pull from oci.element.io. (#1535)
- Upgrade Matrix Authentication Service to v1.24.0.

  Highlights:
  - Update `h2` to address security vulnerability (`RUSTSEC-2026-0258`)
  - Translation updates

  Full Changelogs:
  - [v1.24.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.24.0)

  (#1535)
- Upgrade Element Admin to v0.1.13.

  Highlights:
  - Add a dedicated page to manage user devices and applications being used
  - Fix the accessibility issues the new test suite found

  Full Changelogs:
  - [v0.1.13](https://github.com/element-hq/element-admin/releases/tag/v0.1.13)

  (#1564)

## Fixed

- Fix there being multiple independent Redis `Pods` running during upgrades. (#1557)
- Synapse: Restore the `/tmp` directory.

  Fix an issue where media uploads larger than 100KB would failed due to missing a tmp directory available for writing buffered files.

   - `synapse.ephemeralStorages.nonMediaTmp` handles the `/tmp` directory properties of non-media workers.
   - `synapse.media.ephemeralStorages.media.tmp` handles the `/tmp` directory properties of media workers. (#1566)

## Internal

- Fix configuration consistency tests when `ConfigMaps` were mounted with a `subPath`. (#1566)
- CI: Cleanup old tests skips. (#1567)
- CI: unpin Helm in the tests from v4.2.0. (#1568)


# ESS Community Helm Chart 26.9.0 (2026-09-02)

## Removed / Breaking Changes

- Restrict MatrixRTC authoriser to 1 replica for reliable delayed events support. (#1546)

## Added

- Add support for `emptyDir.medium` configurability. (#1554)
- Add `ephemeralStorages` configuration to all components having `emptyDir` volumes. This allows to configure `sizeLimit` for all of those volumes.

  Note that `matrixTools` related volumes like `rendered-config` are handled globally at `matrixTools.ephemeralStorages.renderedConfig`. (#1545)

## Changed

- Upgrade `matrix-tools` to to 0.10.0.

  - Introduces a new `randbytes` init-secrets generator, which replaces the `hex32` generator.
  - Introduces a new `x25519` init-secrets generator, supporting `der` and `paddedBase64` outputs.

  (#1528, #1529, #1533, #1543)
- Upgrade Element Web to v1.12.27.

  Highlights:
  - Room list: add settings to consider activity as unread
  - Render knock membership events in notifications

  Full Changelogs:
  - [v1.12.27](https://github.com/element-hq/element-web/releases/tag/v1.12.27)

  (#1531)
- Upgrade HAProxy to v3.4.

  Full Changelogs:
  - [v3.4](https://www.haproxy.com/blog/announcing-haproxy-3-4)

  (#1536)
- Upgrade Postgres Exporter to v0.20.1.

  Full Changelogs:
  - [v0.19.0](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.19.0)
  - [v0.19.1](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.19.1)
  - [v0.20.0](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.20.0)
  - [v0.20.1](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.20.1)

  (#1537)
- Upgrade Redis Exporter to v1.90.0.

  Full Changelogs:
  - [v1.85.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.85.0)
  - [v1.86.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.86.0)
  - [v1.87.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.87.0)
  - [v1.88.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.88.0)
  - [v1.89.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.89.0)
  - [v1.90.0](https://github.com/oliver006/redis_exporter/releases/tag/v1.90.0)

  (#1538, #1552)
- Upgrade MatrixRTC SFU to v1.13.6.

  Full Changelogs:
  - [v1.13.6](https://github.com/livekit/livekit/releases/tag/v1.13.6)

  (#1539)
- Make clearer which requests and limits are set by default vs omitted by default. (#1544)
- Remove `/tmp` emptyDir from Synapse pods. If your modules or configuration need a read-write access to /tmp, you should now use `synapse.extraVolumes` and `synapse.extraVolumeMounts` to add this mount point. (#1545)
- Make the `dbid` Synapse uses in Redis explicit. (#1555)
- Configure Redis against the MatrixRTC SFU given it is now deployed for MatrixRTC. (#1555)
- Configure Redis against the MatrixRTC authoriser to prevent calls from failing after restarting it.

  Using an external Redis with the MatrixRTC authoriser is not yet supported. (#1555)
- Move Hookshot to a distinct `dbid` on the shared Redis. (#1555)

## Fixed

- Fix manifests rendering empty `annotations` fields when no pod annotations are configured. (#1540, #1542)

## Internal

- Use `element-io.synapse.ingress.additionalPaths` helper instead of `synapse.ingress.additionalPaths` in `haproxy-partial.cfg`. (#1534)
- Remove leading newlines from values files fragments. (#1541)
- CI: fix annotations test not looking at `Pod` annotations. (#1542)
- CI: Fix deprecation warning about `aiohttp` authentication headers. (#1553)


# ESS Community Helm Chart 26.8.1 (2026-08-21)

## Removed / Breaking Changes

- Removed `matrixRTC.livekitAuth.keysYaml` in favour of `matrixRTC.livekitAuth.{key,secret}`.

  Both were previously available. `keysYaml` gave the impression of allowing multiple keys but this was not functional. (#1519)

## Changed

- Allow configuration of `privilege` in each container's `securityContext`.

  The implicit default of `false` is maintained and made explicit. (#1506)
- Allow `${NAME}` literals in the rendered configuration by escaping.

  e.g. `\${NAME}` would render to `${NAME}` rather than looking for
  an environment variable named `NAME` to replace with. (#1509)
- Upgrade Element Web to v1.12.26.

  Highlights:
  - Tell the user when registration is being rate limited
  - Room list: persist section state (expanded/collapsed)

  Full Changelogs:
  - [v1.12.26](https://github.com/element-hq/element-web/releases/tag/v1.12.26)

  (#1516)
- Upgrade Synapse to v1.159.0.

  Highlights:
  - Add optional support for [MSC4429: Profile Updates for Legacy Sync](https://github.com/matrix-org/matrix-spec-proposals/pull/4429)
  - Fix the `quarantined_media` replication stream never being sent when the configured `quarantined_media_changes` stream writer is a worker.

  Full Changelogs:
  - [v1.159.0](https://github.com/element-hq/synapse/blob/release-v1.159/CHANGES.md)

  (#1517)
- Upgrade Matrix Authentication Service to v1.23.0.

  Highlights:
  - Remove the GraphQL playground
  - Translations updates

  Full Changelogs:
  - [v1.23.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.23.0)

  (#1518)
- Keep client-server API requests to Synapse from the MatrixRTC authoriser internal to the cluster where possible. (#1519)
- Upgrade MatrixRTC Authoriser to v0.6.0.

  Highlights:
  - Log the errors that cause "Unable to create room on SFU"
  - Delegated MatrixRTC leave events via delayed events ([MSC4140](https://github.com/matrix-org/matrix-spec-proposals/pull/4140))

  Full Changelogs:
  - [v0.5.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.5.0)
  - [v0.6.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.6.0)

  (#1519)
- Upgrade MatrixRTC SFU to v1.13.5.

  Full Changelogs:
  - No v1.13.0
  - [v1.13.1](https://github.com/livekit/livekit/releases/tag/v1.13.1)
  - [v1.13.2](https://github.com/livekit/livekit/releases/tag/v1.13.2)
  - [v1.13.3](https://github.com/livekit/livekit/releases/tag/v1.13.3)
  - [v1.13.4](https://github.com/livekit/livekit/releases/tag/v1.13.4)
  - [v1.13.5](https://github.com/livekit/livekit/releases/tag/v1.13.5)

  (#1520)

## Internal

- CI: Upgrade lightkube to 1.0.1. (#1511)
- Fix calling `setup-ess-cluster` externally from the repository. (#1515)
- Fix dependency pin for `cspell-action`. (#1521)


# ESS Community Helm Chart 26.8.0 (2026-08-05)

## Added

- Allow defining relabeling configuration for all `ServiceMonitors`. (#1489)
- Allow defining `metricRelabelings` configuration for all `ServiceMonitors`. (#1491)

## Changed

- Upgrade Element Web to v1.12.25.

  Highlights:
  - Collapse left panel during calls
  - Collapsed URL previews in timeline

  Full Changelogs:
  - [v1.12.25](https://github.com/element-hq/element-web/releases/tag/v1.12.25)

  (#1480)
- Upgrade Synapse to v1.158.0.

  Highlights:
  - Change default room version to 11, implementing [MSC4239](https://github.com/matrix-org/matrix-spec-proposals/pull/4239) as part of Matrix v1.14
  - Return `M_USER_LIMIT_EXCEEDED` error code for media upload limits from [MSC4335](https://github.com/matrix-org/matrix-spec-proposals/pull/4335)
  - Fix `/createRoom` intermittently failing with a 500 error in version 12 rooms when the same user creates several rooms at once, due to colliding room IDs


  Full Changelogs:
  - [v1.158.0](https://github.com/element-hq/synapse/releases/tag/v1.158.0)

  (#1487)
- Upgrade Matrix Authentication Service to v1.22.0.

  Highlights:
  - Accept `[` and `~` in OAuth 2.0 scope tokens
  - Keep the auth action context when changing accounts


  Full Changelogs:
  - [v1.22.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.22.0)

  (#1488)
- Ensure Synapse `Ingresses` have the `k8s.element.io/synapse-instance` like other kinds. (#1495)
- Upgrade Hookshot to v7.4.4.

  Highlights:
  - Do not log webhook URLs to prometheus metrics. Fixes `GHSA-5c49-6fvm-2xvc`

  Full Changelog:
  - [v7.4.4](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.4.4)

  (#1503)

## Internal

- Simplify Dependabot Python configuration. (#1496)
- Remove invalid setting from `pyproject.toml`. (#1502)


# ESS Community Helm Chart 26.7.2 (2026-07-28)

## Security

- Upgrade to Synapse v1.157.2.

  This security release addresses several vulnerabilities. 
  Please upgrade when you can, particularly if your homeserver participates in open federation and/or has untrusted local users.

  #### Security Fixes

  High severity:

  - Fix [ELEMENTSEC-2026-1071](https://github.com/element-hq/synapse/security/advisories/GHSA-fp53-rw9v-hcf9)
  - Fix [ELEMENTSEC-2024-1520](https://github.com/element-hq/synapse/security/advisories/GHSA-rgv2-84w7-5j9p)
  - Fix [ELEMENTSEC-2026-1717](https://github.com/element-hq/synapse/security/advisories/GHSA-27p5-4f45-gx76)
  - Fix [ELEMENTSEC-2026-1721](https://github.com/element-hq/synapse/security/advisories/GHSA-95fh-hv8c-chvq)
  - Fix [ELEMENTSEC-2026-1729](https://github.com/element-hq/synapse/security/advisories/GHSA-cjh7-rcpx-xpf8)
  - Fix [ELEMENTSEC-2026-1740](https://github.com/element-hq/synapse/security/advisories/GHSA-6wjm-9p2x-gvpm)
 
  Moderate severity:

  - Fix [ELEMENTSEC-2026-1714](https://github.com/element-hq/synapse/security/advisories/GHSA-qcjr-46gf-7f4r)
  - Fix [ELEMENTSEC-2026-1718](https://github.com/element-hq/synapse/security/advisories/GHSA-r66v-qhwx-8rg4)
  - Fix [ELEMENTSEC-2026-1751](https://github.com/element-hq/synapse/security/advisories/GHSA-jhcg-5392-5mjw)

  Low severity:

  - Fix [ELEMENTSEC-2026-1703](https://github.com/element-hq/synapse/security/advisories/GHSA-vh4c-pqh4-w3wq)
  - Fix [ELEMENTSEC-2026-1760](https://github.com/element-hq/synapse/security/advisories/GHSA-hgcg-p9gx-fq5f)

  Full Changelogs:
  - [v1.157.2](https://github.com/element-hq/synapse/releases/tag/v1.157.2)

  (#1478)

## Fixed

- Fix `matrixRTC.sfu.exposedServices.*.portType` wrongfully keeping `nodePort` and `externalTrafficPolicy` when set to `ClusterIP`. (#1475)


# ESS Community Helm Chart 26.7.1 (2026-07-24)

## Added

- Add support for configuring `affinity` (nodeAffinity, podAffinity and podAntiAffinity) on component workloads, along with a global `affinity` applied to all components. Each affinity type is resolved independently: a component that sets one type overrides only that type, inheriting the others from the global affinity, and a type can be blanked out per-component by setting it to `{}`. (#1442)
- Allow customising the response headers of the `/.well-known/matrix/*` endpoints via `wellKnownDelegation.headers`. The well-known responses now return `Cache-Control: public, max-age=3600` by default. (#1452)
- Add `matrixRTC.sfu.nodeIPSource` to select which Kubernetes downward API field populates the SFU public IP (`NODE_IP`) when `useStunToDiscoverPublicIP` is `false` and no `manualIP` is provided. Valid values: `hostIP` (default, previous behaviour) and `podIP`. (#1460)
- Add support for configuring `schedulerName` and `runtimeClassName` on component workloads, along with global `schedulerName` and `runtimeClassName` values applied to all components (a per-component value overrides the global one). (#1461)
- Add support for setting `portType` in `matrixRTC.sfu.exposedServices` to `ClusterIP`. (#1465)

## Changed

- Upgrade Hookshot to v7.4.3.

  Highlights:
  - Fix GitHub messages being inlined incorrectly in some cases
  - Fix requests to `GET /oauth` endpoints (Jira, GitHub, OpenProject) throwing an error when required query parameters are missing

  Full Changelogs:
  - [v7.4.3](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.4.3)

  (#1451)
- Upgrade Element Web to v1.12.24.

  Element Call is now the default calling solution in upstream Element Web.
  It was already the default calling solution in ESS Community.
  The setting in the Element Web configuration to disable Element Call has changed.
  It was `features.feature_group_calls: false`.
  It is now `element_call.disable: true`.
  `element_call.use_exclusively` still controls whether legacy voice and video is enabled or not.

  Highlights:
  - Remove legacy room list
  - Adapt OAuth2 implementation to Matrix Spec v1.18
  - Allow disabling legacy calls and make `Voice & Video` settings `Legacy Voice & Video`

  Full Changelogs:
  - [v1.12.24](https://github.com/element-hq/element-web/releases/tag/v1.12.24)

  (#1453)
- Upgrade Synapse to v1.157.1.

  Highlights
  - Support [MSC4446](https://github.com/matrix-org/matrix-spec-proposals/pull/4446) for moving fully read markers backwards
  - Add before and after time filters to the ['Redact events of a user'](https://element-hq.github.io/synapse/v1.157/admin_api/user_admin_api.html#redact-events-of-a-user) Admin API
  - Add an `exclude_rooms_from_presence` configuration option to stop presence being routed between users solely because they share one of the listed rooms

  Full Changelogs:
  - [v1.157.0](https://github.com/element-hq/synapse/releases/tag/v1.157.0)
  - [v1.157.1](https://github.com/element-hq/synapse/releases/tag/v1.157.1)

  (#1454, #1466)
- Upgrade Matrix Authentication Service to v1.21.0.

  Highlights:
  - Don't show client URI on consent screen for Device Authorization Grant
  - Translations updates

  Full Changelogs:
  - [v1.21.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.21.0)

  (#1455)
- Configure Matrix Authentication Service to communicate with any Synapse worker, not only the main process. (#1456)

## Fixed

- Load balance `createRoom` API around available workers instead of a single-one. (#1467)
- Fix an issue where HAProxy could not route to more than 20 instances of a worker. (#1468)

## Internal

- CI: consistently fetch the `Pod` template for workload kinds. (#1462, #1463)


# ESS Community Helm Chart 26.7.0 (2026-07-10)

## Added

- Add support for configuring the `priorityClassName` on component workloads, along with a global `priorityClassName` applied to all components (a per-component value overrides the global one). (#1438)

## Changed

- Upgrade Element Web to v1.12.22.

  Highlights:
  - Room list: add notifications to section headers 
  - Disable URL previews per-message when the message provides a hint

  Full Changelogs:
  - [v1.12.22](https://github.com/element-hq/element-web/releases/tag/v1.12.22)

  (#1423)
- Upgrade Element Admin to v0.1.12.

  Highlights:
  - Add Federation tab

  Full Changelogs:
  - [v0.1.12](https://github.com/element-hq/element-admin/releases/tag/v0.1.12)

  (#1424)
- Add support for configuring `0` replicas on any workload. (#1426)
- Upgrade Matrix Authentication Service to v1.20.0.

  Highlights:
  * Admin API: allow listing and viewing of OAuth 2.0 clients
  * Infer an initial name for the device for the device auth grant

  Full Changelogs
  * [v1.20.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.20.0)

  (#1434)
- Upgrade Synapse to v1.156.0.

  Highlights:
  * Expose [MSC4354 Sticky Events](https://github.com/matrix-org/matrix-spec-proposals/pull/4354) over [MSC4186 (Simplified) Sliding Sync](https://github.com/matrix-org/matrix-spec-proposals/pull/4186)
  * Include `allowed_room_ids` in the `/summary` client-server API response for rooms with restricted join rules, as required by Matrix 1.15
  * Add experimental support for [MSC4491: Invite reasons in room creation](https://github.com/matrix-org/matrix-spec-proposals/pull/4491)

  Full Changelogs:
  * [v1.156.0](https://github.com/element-hq/synapse/releases/tag/v1.156.0)

  (#1435)
- Increase Synapse liveness and readiness probe timeouts. (#1437)
- Upgrade Element Web to v1.12.23.

  Highlights:
  - Move room list sections out of labs

  Full Changelogs:
  - [v1.12.23](https://github.com/element-hq/element-web/releases/tag/v1.12.23)

  (#1439)
- Add session limits to Matrix Authentication Service by default.

  Configure Matrix Authentication Services with soft and hard limits of 50 sessions by default.
  This applies to both interactive and non-interactive sessions.

  The defaults can be raised, to e.g. 75, with

  ```yaml
  matrixAuthenticationService:
    additional:
      session-limits:
        config: |
          experimental:
            session_limit:
              soft_limit: 75
              hard_limit: 75
  ```

  The limits can be removed with

  ```yaml
  matrixAuthenticationService:
    additional:
      session-limits:
        config: |
          experimental:
            session_limit: null
  ``` (#1440)


# ESS Community Helm Chart 26.6.2 (2026-06-17)

## Added

- Add support for configuring `PersistentVolumeClaim` `selector` properties. (#1398)
- Add support for configuring `PersistentVolumeClaim` `volumeName` property. (#1400)

## Changed

- Element Web now disables/enables link preview toggles based on Synapse configuration. (#1396)
- Upgrade Synapse to v1.155.0.

  Highlights:
  - Port the Python Event classes to Rust
  - Fix the `/capabilities` endpoint returning a 500 error on non-media workers when [MSC4452: Preview URL capabilities API](https://github.com/matrix-org/matrix-spec-proposals/pull/4452) is enabled.

  Full Changelogs:
  - [v1.155.0](https://github.com/element-hq/synapse/releases/tag/v1.155.0)

  (#1396)
- Upgrade Matrix Authentication Service to v1.19.0.

  Highlights:
  - Set `X-Frame-Options` header to `DENY` for human facing screens
  - Support per-provider registration token requirements

  Full Changelogs
  - [v1.19.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.19.0)

  (#1397)
- Have Synapse calculate MAU metrics. (#1399)
- Upgrade Hookshot to v7.4.2.

  Highlights:
  - You can now add hints to Hookshot messages to disable URL previews on clients. Uses [MSC4095](https://github.com/matrix-org/matrix-spec-proposals/pull/4095).

  Full Changelogs:
  - [v7.4.0](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.4.0)
  - [v7.4.1](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.4.1)
  - [v7.4.2](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.4.2)

  (#1404)

## Documentation

- Remove orphan reference to `wellKnownDelegation.additional.element`. (#1403)

## Internal

- CI: pin to Helm v4.2.0 in the integration tests. (#1396)
- Pin pytest to `<9` in the `ess-community-integration-tests` package as well, so downstream consumers that `uv tool install` the test package (rather than running from the locked workspace) don't pull pytest 9, which breaks `pytest-asyncio-cooperative`. Completes the pin from #1301. (#1411)


# ESS Community Helm Chart 26.6.1 (2026-06-09)

## Changed

- Revert "Element Web now disables/enables link preview toggles based on Synapse configuration".

  In deployments with specific sets of Synapse workers enabled, the relevant Synapse configuration causes the capabilities API in Synapse v1.154 to fail. (#1390)


# ESS Community Helm Chart 26.6.0 (2026-06-09)

## Added

- Support monitoring Redis.

  Deploys a Redis Exporter sidecar and adds `ServiceMonitor` support. (#1367)

## Changed

- Element Web now disables/enables link preview toggles based on Synapse configuration. (#1290)
- Increased default MatrixRTC authoriser resources for increased stability. (#1334)
- Upgrade Element Web to v1.12.21.

  Highlights:
  - Incoming Element Calls now trigger a regular OS notification
  - Redesign user menu
  - Add support for `m.recent_emoji` account data event

  Full Changelogs:
  - [v1.12.19](https://github.com/element-hq/element-web/releases/tag/v1.12.19)
  - [v1.12.20](https://github.com/element-hq/element-web/releases/tag/v1.12.20)
  - [v1.12.21](https://github.com/element-hq/element-web/releases/tag/v1.12.21)

  (#1357, #1387)
- Upgrade Synapse to v1.154.0.

  Highlights:
  - Add support for [MSC4452: Preview URL capabilities API](https://github.com/matrix-org/matrix-spec-proposals/pull/4452)

  Full Changelogs:
  - [v1.154.0](https://github.com/element-hq/synapse/releases/tag/v1.154.0rc1)

  (#1358)
- Synapse: add `index` label to metrics. (#1364)
- Upgrade MatrixRTC SFU to v1.12.0.

  Highlights:
  - Fix UDP Turn URLs when ipv6 is enabled
  - Fix local ip filtering from ICE candidates

  Full Changelogs:
  - [v1.11.0](https://github.com/livekit/livekit/releases/tag/v1.11.0)
  - [v1.12.0](https://github.com/livekit/livekit/releases/tag/v1.12.0)

  (#1366)
- Upgrade Matrix Authentication Service to v1.18.0.

  Highlights:
  - Disable the device code auto-filling by default
  - Add `oauth.device_code_grant_enabled` configuration option

  Full Changelogs:
  - [v1.18.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.18.0)

  (#1372)
- Allow turning off of QR code login on deployments with Matrix Authentication Service.

  Synapse additional configuration turning off the experimental feature is required:

  ```yaml
  synapse:
    additional:
      disable-qr-code-login.yaml:
        config: |
          experimental_features:
            msc4108_enabled: false
  ``` (#1383)

## Internal

- Have Dependabot manage more directories. (#1375, #1381)


# ESS Community Helm Chart 26.5.1 (2026-05-20)

## Changed

- Rebuild matrix-tools on Golang 1.26. (#1287, #1289)
- Upgrade Element Web to v1.12.18.

  Highlights:
  - Promote "Share encrypted history" from labs
  - Confirm before inviting unknown users to a DM/room

  Full Changelogs:
  - [v1.12.17](https://github.com/element-hq/element-web/releases/tag/v1.12.17)
  - [v1.12.18](https://github.com/element-hq/element-web/releases/tag/v1.12.18)

  (#1303)
- Upgrade Synapse to v1.153.0.

  Highlights:
  - Make ACLs apply to EDUs per [MSC4163](https://github.com/matrix-org/matrix-spec-proposals/pull/4163)
  - Stabilize [MSC3266](https://github.com/matrix-org/matrix-spec-proposals/pull/3266): Room summary API
  - Allow self-requested user erasure (upon account deactivation) to succeed even if Synapse has disabled profile changes

  Full Changelogs:
  - [v1.153.0](https://github.com/element-hq/synapse/releases/tag/v1.153.0)

  (#1304)
- Introduce `concat` command to `matrix-tools`. (#1312)
- Upgrade Hookshot to v7.3.3.

  Highlights:
  - Fix Matrix reply messages being skipped if the reply message could not be read. 
  - Fix a bug where a webhook URL could be randomly regenerated on startup if storage is not available.

  Full Changelogs:
  - [v7.3.3](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.3.3)

  (#1314)
- Upgrade Matrix Authentication Service to v1.17.0.

  Highlights:
  - Remove URL fragments set by upstream identity providers when redirecting to clients
  - Experimental session hard-limits in non-interactive contexts

  Full Changelogs:
  - [v1.17.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.17.0)

  (#1330)

## Fixed

- Fixed `matrixRTC.sfu.exposedServices.rtpUdp` not documenting `externalTrafficPolicy` or `internalTrafficPolicy`. (#1309)
- Ensure `turn.external_tls` is correctly set in the Matrix RTC SFU configuration depending on `matrixRTC.sfu.exposedServices.turnTLS.tlsTerminationOnPod`. (#1310)
- Fix an issue where a custom appservice registration file configured for Hookshot would not be mounted properly into Synapse pods. (#1329)

## Internal

- Pin pytest to pytest 8. (#1301)
- CI: remove unnecessary async markers from integration test fixtures. (#1302)
- CI: collect k3d container logs before cluster logs so that they're available if the cluster hasn't fully started. (#1305)
- CI: poll for the Traefik `Service` having a load-balancer IP rather than waiting. (#1308)
- Add name to `pyproject.toml`. (#1315)
- CI: Configure dependabot to target `uv` ecosystem. (#1319, #1325, #1326)


# ESS Community Helm Chart 26.5.0 (2026-05-07)

## Removed / Breaking Changes

- Disallow the `sso-login` worker in Synapse when Matrix Authentication Service is in use or about to be migrated to. (#1279)

## Added

- Introduce the `mas-helper` worker to support the Matrix Authentication Service admin API endpoints in Synapse. (#1279)

## Changed

- Upgrade Synapse to v1.152.1.

  Highlights:
  - Prevent CPU starvation (Denial of Service) under worker lock contention, additionally capping the `WorkerLock` time out interval to a maximum of 60 seconds. Contributed by Famedly. ([#19394](https://github.com/element-hq/synapse/issues/19394), ELEMENTSEC-2026-1706, [GHSA-8q93-326v-3m7g](https://github.com/element-hq/synapse/security/advisories/GHSA-8q93-326v-3m7g), CVE pending)
  - Prevent pagination ending when a page is full of rejected events. (ELEMENTSEC-2025-1636, [GHSA-6qf2-7x63-mm6v](https://github.com/element-hq/synapse/security/advisories/GHSA-6qf2-7x63-mm6v), CVE pending)

  Full Changelogs:
  - [v1.152.1](https://github.com/element-hq/synapse/releases/tag/v1.152.1)

  (#1282)

## Fixed

- Fix various Synapse Admin APIs relating to users being incorrectly routed to workers if Matrix Authentication Service is enabled. (#1278)


# ESS Community Helm Chart 26.4.1 (2026-05-01)

## Changed

- Upgrade MatrixRTC SFU to v1.10.1.

  Highlights:
  - Fix TURN URL IP addresses

  Full Changelogs:
  - [v1.10.1](https://github.com/livekit/livekit/releases/tag/v1.10.1)

  (#1230)
- Upgrade MatrixRTC Authoriser to v0.4.4.

  Highlights:
  - Update [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195) identity hash to latest update
  - Update [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195) JSON signature to latest update
  - Update dependencies for security updates

  Full Changelogs
  - [v0.4.3](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.4.3)
  - [v0.4.4](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.4.4)

  (#1237, #1245)
- Allow changing of the Synapse database `keepalive` settings that the chart configures. (#1239)
- Upgrade Matrix Authentication Service to v1.16.0.

  Highlights:
  - Translation updates
  - Dependency updates

  Full Changelogs:
  - [v1.16.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.16.0)

  (#1240)
- Default Synapse's URL preview support to on. (#1244)
- Validate that additional configuration supplied directly to the chart is valid YAML/JSON.

  Additional configuration loaded from a `Secret` in the cluster can only be validated at runtime. (#1247)
- Upgrade Element Web to v1.12.16.

  Highlights:
  - Hide spoilers from desktop notifications
  - Update URL Preview settings

  Full Changelogs:
  - [v1.12.15](https://github.com/element-hq/element-web/releases/tag/v1.12.15)
  - [v1.12.16](https://github.com/element-hq/element-web/releases/tag/v1.12.16)

  (#1249)
- Upgrade Synapse to v1.152.0.

  If upgrading directly from ESS Community 25.12.1 or earlier, the [`event_resign` background update](https://element-hq.github.io/synapse/latest/usage/administration/admin_api/background_updates.html) will need to be manually run.
  If ESS Community 25.12.2 to 26.4.0 have been run on a deployment with `initSecrets` enabled (the default), this background update does not need to be manually run.
  If upgrading from ESS Community 25.12.1 or earlier or `initSecrets` was later disabled, full [instructions are available](https://github.com/element-hq/ess-helm/blob/main/docs/maintenance.md#fixing-cve-2026-24044elementsec-2025-1670-manually)

  Highlights:
  - Add a ["Listing quarantined media changes" Admin API](https://element-hq.github.io/synapse/latest/admin_api/media_admin_api.html#listing-quarantined-media-changes) for retrieving a paginated record of when media became (un)quarantined
  - Add a way to re-sign local events with a new signing key
  - Reduce database disk space usage by pruning old rows from `device_lists_changes_in_room`

  Full Changelogs:
  - [v1.152.0](https://github.com/element-hq/synapse/releases/tag/v1.152.0)

  (#1259, #1267)
- Default Element Web's URL previews in unencrypted rooms to on. (#1262)

## Fixed

- Correctly set the external Redis password in Hookshot if configured. (#1236)

## Documentation

- Update `k3s` installation docs to trust the `X-Forwarded-For` header correctly. (#1242)

## Internal

- CI: Fix releasing of integration test suite. (#1241)
- Configure the Traefik instance in `k3d` closer to how we document it. (#1242)
- Fix additional values Jinja template. (#1252)


# ESS Community Helm Chart 26.4.0 (2026-04-14)

## Changed

- Use HTTP2 for Synapse to Matrix Authentication Service traffic.

  This reduces the overhead of token introspection, as Synapse will be able to use a single HTTP/2 connection to Matrix Authentication Service. (#1207)
- Upgrade Synapse to v1.151.0.

  Highlights:
  - Add stable support for [MSC4284](https://github.com/matrix-org/matrix-spec-proposals/pull/4284) Policy Servers
  - Update and stabilize support for [MSC2666](https://github.com/matrix-org/matrix-spec-proposals/pull/2666): Get rooms in common with another user
  - Allow Synapse to start up even when discovery fails for an OpenID Connect provider

  Full Changelogs:
  - [v1.151.0](https://github.com/element-hq/synapse/releases/tag/v1.151.0)

  (#1207)
- Upgrade Matrix Authentication Service to v1.15.0.

  Highlights:
  - Fix scheduled jobs automatic cleanup not working in some conditions

  Full Changelogs:
  - [v1.15.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.15.0)

  (#1208)
- Upgrade Element Web to v1.12.14.

  Highlights:
  - Improve performance of the room list
  - Hide the names of banned users behind a spoiler tag

  Full Changelogs:
  - [v1.12.14](https://github.com/element-hq/element-web/releases/tag/v1.12.14)

  (#1209)
- Improve the schema validation for chart credentials. (#1217)
- Simplify the `maxUnavailable` calculation for `Deployments`. (#1225)
- Configure `web_client_location` in Synapse with the URL of the Element Web. (#1226)

## Fixed

- Add missing credential checks for Hookshot credentials and Synapse external Redis. (#1217)
- Fix extra quotes being added around the Redis password in the Hookshot configuration. (#1222)

## Documentation

- Added some text to the advanced instructions on how to configure the storage settings for K3s (see https://github.com/element-hq/ess-helm/pull/1206 for details). (#1206)
- Add uv example to install ess-migration-tool. (#1212)

## Internal

- Fix releasing of the ESS Community integration tests package to PyPI. (#1218)
- CI: output the YAML of resources into `.yaml` files rather than `.txt.yaml` files. (#1220)


# ESS Community Helm Chart 26.3.2 (2026-04-01)

## Added

- Allow configuration of `storage.storageClassName` and `storage.resourcePolicy` as defaults across all constructed `PersistentVolumeClaims`.

  The individual values can still be overridden on a per-`PersistentVolumeClaim` basis as before. (#1203)

## Changed

- Upgrade Matrix RTC SFU to 1.10.0.

  Resolves CVE-2026-33186.

  Full Changelogs:
  - [v1.10.0](https://github.com/livekit/livekit/releases/tag/v1.10.0)

  (#1191)
- Configure Synapse to use the system CA trust store for Postgres connections if `sslMode: verify-full`. (#1202)
- Upgrade Matrix RTC LiveKit JWT Service to v0.4.2.

  Resolves CVE-2026-26014 and CVE-2026-33186.

  Full Changelogs:
  - [v0.4.2](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.4.2)

  (#1205)
- Switch back to ESS Synapse variant.

  Regression in 26.3.1. (#1210)

## Internal

- CI: Publish ESS tests as a python package for use in external projects and developers environments. (#1185, #1192, #1193, #1196, #1197, #1199)
- CI: Use a python script to generate logs. (#1192)
- CI: Cache `pyhelm` pulled chart relatively to the runner directory, not to the script install path. (#1198)
- Developers: Move `.ca` to `~/.config/ess-helm-ca`. (#1198, #1201)
- CI: Log the content of the cache when `pyhelm` cache fails to hit. (#1200)


# ESS Community Helm Chart 26.3.1 (2026-03-25)

## Changed

- Synapse: Change `database.args.database` and replace with `database.args.dbname`. (#1151)
- Upgrade Element Admin to v0.1.11.

  Highlights:
  - Rename `Moderation` to `Supervision`
  - Use upstream `nginx` configuration

  Full Changelogs:
  - [v0.1.11](https://github.com/element-hq/element-admin/releases/tag/v0.1.11)

  (#1170)
- Raise the default size of Synapse's connection pool.

  Goes from 3-5 (min-max) to 5-10.
  These settings can be overridden with additional Synapse configuration. (#1171)
- Upgrade Element Web to v1.12.13.

  Highlights:
  - Upgrade Element Call for new picture-in-picture designs
  - Fix "key storage out of sync" appearing when key storage is actually fine

  Full Changelogs:
  - [v1.12.13](https://github.com/element-hq/element-web/releases/tag/v1.12.13)

  (#1173)
- Allow configuration of the resources for Synapse's check config `Job`.

  Rather than using the resources for the Synapse `main` process. (#1174)
- Upgrade Synapse to v1.150.0.

  Highlights:
  - When Matrix Authentication Service (MAS) integration is enabled, allow MAS to set the user locked status in Synapse
  - Fix a bug introduced in v1.26.0 that caused deactivated, erased users to not be removed from the user directory
  - Allow caching of the `/versions` and `/auth_metadata` public endpoints

  Full Changelogs:
  - [v1.150.0](https://github.com/element-hq/synapse/releases/tag/v1.150.0)

  (#1175)
- Upgrade Matrix Authentication Service to v1.14.0.

  Highlights:
  - Synchronise the user `locked` flag to Synapse
  - Respect HTTP Proxy environment variables in outgoing HTTP requests

  Full Changelogs:
  - [v1.14.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.14.0)

  (#1176)

## Fixed

- Fix extra quotes being added around the Redis password in the Synapse configuration template. (#1164)
- Element Web: Fix `Cache-Control` header on `/i18n`. (#1167)

## Documentation

- Migration: Adjust Migrating documentation to use the new `ess-migration-tool` command. (#1147)
- Improve developer documentation. (#1172)

## Internal

- CI: Separate the ingress manifests tests in 3 test runs. (#1144)
- Ensure the test cluster can see the external IP correctly. (#1177)


# ESS Community Helm Chart 26.3.0 (2026-03-18)

## Removed / Breaking Changes

- Matrix RTC: Change the default ports to move them to the proper default Kubernetes static range.

  Kubernetes default static range contains ports 30000-30085. The new Matrix RTC exposed services have been moved to :
  - Matrix RTC TCP : 30001
  - Matrix RTC UDP : 30002
  - Matrix RTC Turn TLS: 30003
  - Matrix RTC Turn: 30004

  If you want to keep using the previously set static ports, you can do so by adding the following to your values files :

  ```yml
  matrixRTC:
    sfu:
      exposedServices:
        rtcTcp:
          port: 30881
        rtcMuxedUdp:
          port: 30882
        turnTLS:
          port: 31443
        turn:
          port: 31748
  ```

  (#1118, #1123)

## Added

- Add support for Matrix Authentication Service to migration scripts. (#1083)
- Add example config for Caddy reverse proxy. (#1087)
- Added support for external Redis configuration (`synapse.redis`, `hookshot.redis`) allowing use of managed Redis services (AWS Elasticache, Azure Cache for Redis, etc.) instead of the internal Redis deployment. Each Redis-using component uses the chart Redis unless it has been independently configured with an external Redis. When external Redis is configured for all components, the internal Redis Deployment, Service, ConfigMap, and ServiceAccount are automatically skipped. (#1143)

## Changed

- Remove unstable MSC2965 details from Well Known Files.

  Native OIDC (Matrix Authentication Service) support is advertised through `/auth_metadata` availability.

  The classic Element applications need to be upgraded to the following versions:
  - Element Android: [v1.6.50](https://github.com/element-hq/element-android/releases/tag/v1.6.50)
  - Element iOS: [v1.11.34](https://github.com/element-hq/element-ios/releases/tag/v1.11.34)

  (#898)
- Migration script : Add supports automatically discovering extra files referenced by Synapse configuration and outputs them to Kubernetes ConfigMaps manifests. (#1067, #1085, #1117)
- Add support for Synapse workers discovery in migration script. (#1080, #1106)
- Use double quotes string-scalar in `Chart.yaml` for consistency with CI values files. (#1081, #1084)
- Add optional file pattern argument to `scripts/ct-lint.sh` to allow selective linting of files, similar to `scripts/assemble_ci_values_files_from_fragments.sh`. (#1103)
- Matrix Authentication Service: Remove hardcoded `kid` from secret keys in the config file, and let Matrix Authentication Service automatically derive them.

  Matrix Authentication Service includes the `kid` it used when signing JWTs, like `id_tokens`, which helps consumers verify using the right key. The Matrix specifications doesn't make use of `id_tokens`, so there is no impact changing the `kid` and letting it derive one automatically at runtime. (#1112)
- Upgrade Element Web to v1.12.12.

  Highlights:
  - Add stable support for MSC4380 invite blocking
  - Hide the names of banned users behind a spoiler tag

  Full Changelogs:
  - [v1.12.12](https://github.com/element-hq/element-web/releases/tag/v1.12.12)

  (#1120)
- Upgrade Matrix Authentication Service to v1.13.0.

  Highlights:
  - Support MSC4198 login_hint in account management URI

  Full Changelogs:
  - [v1.13.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.13.0)

  (#1121)
- Upgrade Synapse to v1.149.1.

  Highlights:
  - Add stable support for [MSC4380](https://github.com/matrix-org/matrix-spec-proposals/pull/4380) invite blocking
  - Add experimental support for [MSC4388: Secure out-of-band channel for sign in with QR](https://github.com/matrix-org/matrix-spec-proposals/pull/4388)
  - Fix `/sync` missing membership event in `state_after` (experimental [MSC4222](https://github.com/matrix-org/matrix-spec-proposals/pull/4222) implementation) in some scenarios

  Full Changelogs:
  - [v1.149.0](https://github.com/element-hq/synapse/releases/tag/v1.149.0)
  - [v1.149.1](https://github.com/element-hq/synapse/releases/tag/v1.149.1)

  (#1122)
- Upgrade Matrix RTC SFU to 1.9.12.

  Full Changelogs:
  - [v1.9.2](https://github.com/livekit/livekit/releases/tag/v1.9.2)
  - [v1.9.3](https://github.com/livekit/livekit/releases/tag/v1.9.3)
  - [v1.9.4](https://github.com/livekit/livekit/releases/tag/v1.9.4)
  - [v1.9.6](https://github.com/livekit/livekit/releases/tag/v1.9.6)
  - [v1.9.7](https://github.com/livekit/livekit/releases/tag/v1.9.7)
  - [v1.9.8](https://github.com/livekit/livekit/releases/tag/v1.9.8)
  - [v1.9.9](https://github.com/livekit/livekit/releases/tag/v1.9.9)
  - [v1.9.10](https://github.com/livekit/livekit/releases/tag/v1.9.10)
  - [v1.9.11](https://github.com/livekit/livekit/releases/tag/v1.9.11)
  - [v1.9.12](https://github.com/livekit/livekit/releases/tag/v1.9.12)

  (#1127)
- Upgrade MatrixRTC authoriser to v0.4.1 for [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195) compliance.

  Highlights:
  - Introduces the new [MSC4195](https://github.com/matrix-org/matrix-spec-proposals/pull/4195)-compliant request flow

  Full Changelogs:
  - [v0.4.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.4.0)
  - [v0.4.1](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.4.1)

  (#1128)

## Fixed

- Matrix RTC: Fix an issue where LiveKit would crash if setting `exposedServices.turnTLS.port` to `443` when not using `HostPort` `portType`. (#1079)
- Fix HAProxy memory leak in dual-stack clusters.

  In dual-stack clusters the IP of the backend server for each Synapse `Pod`
  flaps between the IPv4 & IPv6 address every second or so. This causes a memory leak.

  Configure HAProxy to only use the IPv4 or IPv6 address based on the value of
  `networking.ipFamily`. In the case of `dual-stack` (the default value), the IPv4
  address is used. As such IPv6 only clusters must now set `networking.ipFamily: ipv6`. (#1124)
- Fix Element Admin not starting in an IPv6 only cluster. (#1125)
- Fix Hookshot not starting in an IPv6 only cluster. (#1126)

## Documentation

- Fix the link to the "Quick setup" section in the README. (#1136)

## Internal

- CI: Verify nested values behaviour in migration scripts. (#1077)
- CI: Log the last exception happening when waiting for an ingress to become ready. (#1078)
- CI: Use a composite action to share the ASDF cache run steps. (#1082)
- CI: Cache asdf in manifests tests. (#1082)
- Use helm standard function to transform string to env var name. (#1094)
- CI: Fix `KeyError` being raised when logging the reason a volume could not be found in configuration consistency tests. (#1095)
- CI: exempt dependabot from copyright-dates check. (#1096)
- CI: skip trying to login to DockerHub on forks. (#1096)
- Scripts: Do not escape strings automatically in our Jinja files. (#1097)
- Rewrite postgres databases handling to make enhance the script readability. (#1101)
- Improve error messages in `chart_from_ci_cache` to include specific details about missing charts and cache locations. (#1102)
- CI: Run zizmor security scan against ess-helm github action workflows. (#1107, #1114, #1115, #1116, #1119, #1140)
- CI: Document manifests tests with docstring and better assertion messages. (#1108)
- CI: Matrix RTC pytest now uses DynamicNodePort to avoid port conflicts. (#1118)
- CI: Replace `poetry` with `uv` for python package manager. (#1129)
- CI: Fix an issue with `matrix-tools` image sometimes not being pushed until we retry the job. (#1142)


# ESS Community Helm Chart 26.2.3 (2026-02-26)

## Added

- Add a script to migrate existing Synapse configuration to ESS Community values.

  - The script will generate a valid ESS Values file based on an existing Synapse configuration.
  - The script supports automatically discovering secrets and outputs them to Kubernetes Secrets manifests.

  (#1052, #1056, #1058)
- Add `tlsTerminationOnPod` property to matrix-rtc TURN TLS service for external TLS termination support. (#1053)

## Changed

- Upgrade Matrix Authentication Service to v1.12.0.

  Highlights:
  - Allow `+` in usernames, as per the Matrix spec
  - Fix compat token refresh giving back a consumed token
  - Add a default `Message-ID` when sending emails

  Full Changelogs:
  - [v1.12.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.12.0)

  (#1066)
- Upgrade Element Web to v1.12.11.

  Highlights:
  - Update the room list visuals in order to have better contrast
  - Remove server acl status/summaries from timeline

  Full Changelogs:
  - [v1.12.11](https://github.com/element-hq/element-web/releases/tag/v1.12.11)

  (#1068)
- Upgrade Synapse to v1.148.0.

  Highlights:
  - Support sending and receiving [MSC4354 Sticky Event](https://github.com/matrix-org/matrix-spec-proposals/pull/4354) metadata

  Full Changelogs:
  - [v1.148.0](https://github.com/element-hq/synapse/releases/tag/v1.148.0)

  (#1069)

## Fixed

- Ensure all `Deployments` and `StatefulSets` have `restartPolicy: Always` in their `spec.template.spec` so that their `Pods` are always correctly restarted. (#1055)
- Ensure all `Jobs` have `restartPolicy: Never` in their `spec.template.spec` so that failed `Pods` are kept around. (#1055)
- Don't wait for the chart Synapse to be available to start Hookshot when an external Synapse is used. (#1062)

## Documentation

- Document how to troubleshoot Matrix RTC SFU connectivity. (#1051)

## Internal

- CI: Cache Helm OCI dependencies for the current week. (#1057, #1070)
- CI: test that all references to `Services` in the chart exist. (#1062)
- Make `scripts/assemble_ci_values_files_from_fragments.sh` use standard characters classes and not GNU extensions for improved portability. (#1063)
- Allow passing of additional options when creating the `k3d` cluster. (#1064)
- CI: Export k3d debug logs. (#1070)
- CI: Do not setup cert-manager in integration tests as its only used for local testing. (#1070)
- CI: Retry setting up prometheus operator CRDs to kill flakes. (#1072)
- CI: Retry Turn TLS connectivity in case of unexpected EOF Errors. (#1073, #1074)
- CI: Cache dependencies installed with asdf. (#1075)


# ESS Community Helm Chart 26.2.2 (2026-02-18)

## Changed

- Upgrade Matrix Authentication Service to v1.11.0.

  Highlights:
  - Make the compat login SSO redirect query parameters ignore invalid values
  - Clean up unsupported threepids from already deactivated users
  - Cleanup finished OAuth 2.0 sessions
  - Cleanup finished user/browser sessions
  - Clear out last active IP on each session after 30 days

  Full Changelogs:
  - [v1.11.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.11.0)

  (#1035)
- Update `matrix-tools` base image to Debian 13.

  For compatibility with syn2mas v1.11 (#1042)

## Documentation

- Update README diagram to represent Hookshot. (#1039)


# ESS Community Helm Chart 26.2.1 (2026-02-13)

## Changed

- Upgrade Synapse to v1.147.1.

  Highlights:
  * Don't retry joining partial state rooms all at once on startup.
  * Block federation requests and events authenticated using a known insecure signing key. See `CVE-2026-24044` / `ELEMENTSEC-2025-1670`.

  Full Changelogs:
  * [v1.147.0](https://github.com/element-hq/synapse/releases/tag/v1.147.0)

  (#1031)
- Upgrade Element Web to v1.12.10.

  Highlights:
  - Allow Element Call widgets to receive sticky events
  - Add option for sorting by rooms with unread messages in the room list view

  Full Changelogs:
  - [v1.12.10](https://github.com/element-hq/element-web/releases/tag/v1.12.10)

  (#1034)

## Documentation

- Document how to manually fix `CVE-2026-24044`/`ELEMENTSEC-2025-1670`. (#1037)

## Internal

- Add strict schema validation test for MAS config. (#1026, #1030)
- Merge matrix-tools fixes related to `CVE-2026-24044` / `ELEMENTSEC-2025-1670` to main. (#1036)


# ESS Community Helm Chart 26.2.0 (2026-02-05)

## Changed

- Set default permissions on Hookshot so that local users only have permissions to manage integrations and connections.

  Permissions should be adjusted to give specific users the ability to administer integrations, e.g.
  ```yaml
  hookshot:
    additional:
      permissions.yaml:
        config: |
          permissions:
          - actor: {{ $.Values.serverName | quote }}
            services:
            - service: "*"
              level: manageConnections
          - action: "@an-admin-user:{{ $.Values.serverName }}"
            services:
            - service: "*"
              level: admin
  ``` (#1010, #1014)
- Update the test cluster values so that Hookshot can make requests to cluster-internal IP addresses. (#1010, #1018, #1023)

## Fixed

- Fix Hookshot widgets not being available when using the Synapse `Ingress` / not having a dedicated Hookshot `Ingress`. (#1010)

## Internal

- CI: Export logs of all k3d namespaces. (#1015)
- CI: Remove code duplication that existed between `pytest` integration test suite and `setup_test_cluster.sh` script. (#1016, #1017)
- CI: Use OCI repository to install `cert-manager` and `prometheus-operator-crds`. (#1020)
- CI: Support `--rollback-on-failure` helm 4 parameter. (#1022)


# ESS Community Helm Chart 26.1.3 (2026-01-28)

## Changed

- Upgrade Element Web to v1.12.9.

  Highlights:
  - Allow local log downloads instead of a bug report endpoint URL.
  - Support for stable [MSC4191](https://github.com/matrix-org/matrix-spec-proposals/pull/4191) account management action parameter
  - Support for stable m.oauth UIA stage from [MSC4312](https://github.com/matrix-org/matrix-spec-proposals/pull/4312)

  Full Changelogs:
  - [v1.12.9](https://github.com/element-hq/element-web/releases/tag/v1.12.9)

  (#981)
- Upgrade Matrix Authentication Service to v1.10.0.

  Highlights:
  - Support for stable [MSC3824](https://github.com/matrix-org/matrix-spec-proposals/pull/3824) (OAuth 2.0 API aware clients) values
  - Support for stable [MSC4191](https://github.com/matrix-org/matrix-spec-proposals/pull/4191) account management actions
  - Cleanup various old, soft-deleted entities from the database.

  Full Changelogs:
  - [v1.10.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.10.0)

  (#990)
- Upgrade Synapse to v1.146.0.

  Highlights:
  - Stabilise support for [MSC4312](https://github.com/matrix-org/matrix-spec-proposals/pull/4312)'s `m.oauth` User-Interactive Auth stage for resetting cross-signing identity with the OAuth 2.0 API.
  - Fix joining a restricted v12 room locally when no local room creator is present but local users with sufficient power levels are.
  - Fixed parallel calls to `/_matrix/media/v1/create` being rate-limited for appservices even if `rate_limited: false` was set in the registration.

  Full Changelogs:
  - [v1.146.0](https://github.com/element-hq/synapse/releases/tag/v1.146.0)

  (#992)


# ESS Community Helm Chart 26.1.2 (2026-01-27)

## Added

- Add support for configuring `internalTrafficPolicy` for services behind ingresses. (#999)
- Add support for configuring `externalTrafficPolicy` for `NodePort` and `LoadBalancer` services behind ingresses. (#1000)
- Add support for configuring `externalTrafficPolicy` to `exposedServices`. (#1001)
- Add support for configuring `internalTrafficPolicy` to `exposedServices`. (#1001)
- Add support to customize `nodePort` of exposed services.

  `nodePort` property of `exposedServices.*` is now a string template taking two parameters:
  - `context`: The exposed service values context `*.exposedServices.<svc>`
  - `root` : The helm $ root values context

  On Matrix RTC values, the `nodePort` template defaults to `{{ .context.port }}` so that the `nodePort`
  is the same as `port`. Setting the template to an empty string will skip setting `nodePort`
  on the service.

  (#1002)
- Add support for configuring `externalIPs` of exposed services. (#1006)
- Add support for configuring annotations of Ingress services. (#1007)
- Add support for configuring `externalIPs` of Ingress services. (#1007)

## Changed

- Hookshot: Disable encryption by default as it is still experimental. (#995)
- Hookshot: Use appservice fully qualified domain name in the registration file. (#996)
- Hookshot: Publish service unready address. (#996)
- Hookshot: Enable adding widgets in rooms where it is invited by default. (#997)
- Change default `externalTrafficPolicy` for the SFU exposed services from `Local` to Kubernetes defaults `Cluster`. (#1001)
- Update Hookshot to 7.3.1.

  Highlights :
  - Add generic webhook transformation JS snippet which can handle GitLab Pipeline payloads under `contrib/jsTransformationFunctions/gitlab-pipeline.js`
  - Add generic webhook transformation JS snippet to format text as code block under `contrib/jsTransformationFunctions/format-as-code.js`
  - Fix the `!hookshot help` command not working

  Full Changelogs:
  - [7.3.1](https://github.com/matrix-org/matrix-hookshot/releases/tag/7.3.1)

  (#1008)

## Fixed

- Matrix RTC: Fix a templating issue when turn was enabled with  a cert-manager issuer to generate the tls secret. (#989)
- Hookshot: Fix a templating issue when Matrix Authentication Service is enabled if Hookshot was enabled without an Ingress. (#993)

## Documentation

- Document how to setup and configure Hookshot. (#988)

## Internal

- CI: pin Helm to 3.19.4 in the manifest tests to avoid a bug with merging null values. (#994)
- CI: Add test running Hookshot with Matrix Authentication Service enabled. (#995)
- Build services schema using a common service.json file. (#1003)


# ESS Community Helm Chart 26.1.1 (2026-01-22)

## Removed / Breaking Changes

- Move Synapse's Redis to a top-level shared component that can be used by multiple components of the chart.

  There is no impact when using the default values, but if you have customised values under the `synapse.redis` key, you will need to update them to be under the new top-level `redis` redis. (#972)

## Added

- Add `extraInitContainers` support to all workloads. (#971)
- Matrix RTC: Add support for configuring Turn TLS to help RTC traffic go through corporate Wifi networks and firewalls. (#976)
- Add support for generating appservice registration files with `matrix-tools`. (#979)
- Add support for Hookshot installation in ESS Community.

  [Hookshot](https://matrix-org.github.io/matrix-hookshot/latest/hookshot.html) is a Matrix Bot for connecting to external services.
  It is not enabled by default, but can be enabled by setting `hookshot.enabled: true`. (#979, #986)
- Matrix RTC: Add support for configuring UDP Turn. (#982)

## Changed

- Support generator arguments in `matrix-tools` secret generation. (#973)
- Support configuring the RSA key size generated by `matrix-tools`. (#973)
- Support exporting RSA key as DER and PEM `matrix-tools`. (#973)
- `matrixRTC.sfu.exposedServices.*.portType` are now an enum, and only accepts `NodePort`, `HostPort` and `LoadBalancer`. (#976)
- Few corrections to the README. (#980)
- Specify service type `ClusterIP` for internal services of Matrix RTC and Synapse. (#985)

## Documentation

- Make documentation clearer that some configuration options can't be changed by the additional configuration mechanism. (#975)


# ESS Community Helm Chart 26.1.0 (2026-01-14)

## Added

- Add support for `extraVolumes` and `extraVolumeMounts` in components values. (#957, #965)

## Changed

- Upgrade Element Web to v1.12.8.

  Highlights:
  - Update polls UX to match EX Mobile and improve accessibility.
  - [MSC4380](https://github.com/matrix-org/matrix-spec-proposals/pull/4380) Invite blocking support
  - Update history visibility UX


  Full Changelogs:
  - [v1.12.7](https://github.com/element-hq/element-web/releases/tag/v1.12.7)
  - [v1.12.8](https://github.com/element-hq/element-web/releases/tag/v1.12.8)

  (#931, #960)
- Adjust generated file copyright headers for 2026. (#943)
- Revert change of Matrix Authentication Service deployment's `maxSurge` to 0. (#961)
- Upgrade Matrix Authentication Service to v1.9.0.

  Highlights:
  - Fix running multiple migration process in parallel

  Full Changelogs:
  - [v1.9.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.9.0)

  (#961)
- Upgrade Synapse to v1.145.0.

  Highlights:
  - Add memberships endpoint to the admin API. This is useful for forensics and T&S purpose
  - Add worker support to GET `/_synapse/admin/v2/users/<user_id>`

  Full Changelogs:
  - [v1.145.0](https://github.com/element-hq/synapse/releases/tag/v1.145.0)

  (#962)
- Separate post-deployment hints and domains in NOTES. (#968)

## Internal

- CI: set timeouts for curl so it doesn't attempt to connect for longer than `Pod` startup time. (#935)
- CI: wait a bit longer for the `Ingress` controller to be available. (#942)
- CI: run most jobs on maintenance branches too. (#945)
- CI: Adjust Go version used to test matrix-tools to 1.25. (#952)
- CI: Set a maximum number of cooperative asyncio tasks. (#966)


# ESS Community Helm Chart 25.12.2 (2025-12-19)

## Security

- Fix critical security issue tracked as `ELEMENTSEC-2025-1670`.

  This release is a critical security update to address an issue affecting all versions of ESS Community and ESS Pro. ESS Classic and other Synapse-based deployments are not affected.

  The issue only has an impact when federation APIs are exposed to an untrusted network. Deployments that are not currently federating, or that only federate in a closed, trusted federation, are not impacted. These deployments should not enable public federation without first applying this update.

  We advise you to apply the update as quickly as possible. (#943)


# ESS Community Helm Chart 25.12.1 (2025-12-12)

## Removed / Breaking Changes

- The MatrixRTC SFU now restricts creation of calls to users on the local homeserver.

  This can be changed back to allowing anyone to create calls on the SFU by by setting `matrixRTC.restrictRoomCreationToLocalUsers: false`. (#926)

## Changed

- Upgrade Synapse to v1.144.0.

  Highlights:
  - Add experimental implementation of [MSC4380](https://github.com/matrix-org/matrix-spec-proposals/pull/4380) (invite blocking).
  - Allow the restarting delayed events endpoint for MatrixRTC to be served by workers.

  Full Changelogs:
  - [v1.144.0](https://github.com/element-hq/synapse/releases/tag/v1.144.0)

  (#915)
- Upgrade Matrix Authentication Service to v1.8.0.

  Highlights:
  - Add more options to deal with localpart conflicts on upstream OAuth 2.0 login.
  - Option to skip confirmation when registering through an upstream OAuth provider.

  Full Changelogs:
  - [v1.8.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.8.0)

  (#916)
- Support configuring IPv4-only, IPv6-only or Dual-Stack component binds by configuring `networking.ipFamily`.

  Defaults to `dual-stack` but if you are in a cluster where IPv6 support is either disabled at boot or compiled out you may need to set this to `ipv4` (#921)
- Allow Synapse and Matrix Authentication Service to receive traffic over IPv6. (#921)
- Removed some unused code from the `initSecrets` generation container.

  Also complete the docs on the secret types it supports. (#927)
- Upgrade Element Admin to v0.1.10.

  Highlights :
  - Fixed a crash in the moderation tab when the Adminbot endpoint is unavailable
  - Added the ability to delete rooms
  - Made the language switcher keyboard navigable
  - Updated translations for better user experience

  Full Changelogs:
  - [v0.1.10](https://github.com/element-hq/element-admin/releases/tag/v0.1.10)

  (#932)


# ESS Community Helm Chart 25.12.0 (2025-12-04)

## Removed / Breaking Changes

- Remove `imagePullSecrets` in favour of `image.pullSecrets`.

  As of 25.10.1 `imagePullSecrets` was deprecated in favour of `image.pullSecrets`.
  It has now been removed and attempting to use `imagePullSecrets` will trigger a schema
  validation error. (#901)
- Remove the ability to set `rtc.{use_external_ip,node_ip}` via `matrixRTC.sfu.additional` in favour of `matrixRTC.sfu.{useStunToDiscoverPublicIP,manualIP}`.

  As of 25.9.1 `matrixRTC.sfu.{useStunToDiscoverPublicIP,manualIP}` were introduced to provide direct values for these settings. Attempting to set
  these via `matrixRTC.sfu.additional` will result in your values being ignored. (#901)

## Changed

- Upgrade Element Web to v1.12.6.

  Highlights:
  - Remove mentions from forwarded messages.
  - Improve aria attributes on the emoji picker.
  - Support using Element Call for voice calls in DMs.

  Full Changelogs:
  - [v1.12.4](https://github.com/element-hq/element-web/releases/tag/v1.12.4)
  - [v1.12.5](https://github.com/element-hq/element-web/releases/tag/v1.12.5)
  - [v1.12.6](https://github.com/element-hq/element-web/releases/tag/v1.12.6)

  (#865, #903, #918)
- Remove hard-coded `podAntiAffinity` for `Deployments` that had set `replicas > 2`. (#867)
- Support `topologySpreadConstraints` on all workloads, not just select ones. (#867)
- Set a soft, default `topologySpreadConstraints` for all workloads.

  The can be removed by setting `topologySpreadConstraints` to `[]` at the top-level or
  overridden on a per-component basis by setting that component's `topologySpreadConstraints`. (#867)
- Unify management of `StatefulSet.spec` along with `Deployment.spec`. (#872)
- Upgrade Synapse to v1.143.0.

  Highlights:
  - Update MSC4140 delayed event support, for separate endpoints.

  Full Changelogs:
  - [v1.143.0](https://github.com/element-hq/synapse/releases/tag/v1.143.0)

  (#876)
- Upgrade Matrix Authentication Service to v1.7.0.

  Highlights:
  - Interactively help users choosing a username.

  Full Changelogs:
  - [v1.7.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.7.0)

  (#878)
- Change Element Web and MatrixRTC SFU `Ingresses` to target `Service` port names rather than numbers. (#879)
- Harmonise the hook weights and reduce the number of distinct hook weight values.

  This should speed up installs and upgrades as now there are only 2 distinct pre-install/pre-upgrade hook weights. (#880)
- Better handle the only worker-capable delayed-events endpoint. (#889)
- Remove explicit configuration of HAProxy `maxconn` at the global and backend level.

  This improves the compatibility with microk8s clusters that don't raise `ulimits` by default. (#890)
- Upgrade Element Admin to v0.1.9.

  Highlights:
  - Integration with the ESS Pro Adminbot

  Full Changelogs:
  - [v0.1.9](https://github.com/element-hq/element-admin/releases/tag/v0.1.9)

  (#900)
- Listen for HAProxy traffic over IPv6. (#905)
- Change `ipFamilyPolicy` to `PreferDualStack` for all services to expose them over dual-stack where possible. (#907)
- Change Matrix Authentication Service deployment `maxSurge` to 0.

  We have seen migrations race conditions happening during Matrix Authentication Service pods
  rollout. This sets `maxSurge` to 0 to try to make sure only 1 pod at a time runs the
  migration process. (#910, #914)

## Fixed

- Change Postgres `emptyDirs` to be memory backed. (#894)
- Ensure Postgres is fully setup before marking as available or live. (#897)
- Fix Matrix Authentication Service secrets config generation so private keys coming from an external secret are correctly referenced. (#908)

## Internal

- CI: switch from kind to k3d for integration tests. (#871)
- CI: simplify manifest test setup now that we care less about which deployables are in-use for a given values file. (#877)
- CI: add tests covering the weights and phases of Helm hooks. (#880, #884)
- Document why we don't use `passfile` for Synapse & MAS' Postgres configuration. (#881)
- CI: Don't add New Vector Ltd copyright to new ci values files. (#882)
- CI: add concurrency limit per branch to prevent too many concurrent jobs. (#883)
- CI: validate that all `emptyDirs` are memory backed. (#894)
- CI: Make sure `init-secrets` job is not created when no secrets needs to be generated. (#896)
- CI: Enhance manifests caching in manifests pytest runs. (#899)
- CI: Make cached manifests immutable to avoid issues where they might be mutated during test runs, causing races. (#899)
- CI: stop flakes in `test_pods_monitored`. (#902)
- CI: fix image verifications step failing on PRs on forks. (#909)
- CI: adjust expected status codes to retry on the upgrade integration tests. (#913)


# ESS Community Helm Chart 25.11.1 (2025-11-14)

## Changed

- Upgrade Matrix Authentication Service to v1.6.0.

  Highlights:
  - Be strict about undefined variables in templates

  Full Changelogs:
  - [v1.6.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.6.0)

  (#852)
- Upgrade Synapse to v1.142.0.

  Highlights:
  - Add an Admin API to allow an admin to fetch the space/room hierarchy for a given space.

  Full Changelogs:
  - [v1.142.0](https://github.com/element-hq/synapse/releases/tag/v1.142.0)

  (#853)

## Internal

- CI: validate that images are AMD64 & ARM64. (#859)
- CI: unify manifest tests around `Pod` replicas. (#866)


# ESS Community Helm Chart 25.11.0 (2025-11-06)

## Changed

- Upgrade Element Web to v1.12.3.

  Highlights:
  - Fix sort order in space hierarchy.
  - New Room list: don't display message preview of thread.

  Full Changelogs:
  - [v1.12.3](https://github.com/element-hq/element-web/releases/tag/v1.12.3)

  (#842)
- Re-add the chart's icon. (#848)
- Update README. (#854)
- Configure experimental MSC4143 advertisement in Synapse when MatrixRTC is enabled.

  This is in addition to the MSC4143 advertisement on the client well-known endpoint for now, but it is expected to replace it in time. (#855)
- Update Element Web's default bug report URL to use the dedicated subdomain for bug reporting. (#856)

## Fixed

- Fix an issue where the chart could not be deployed against clusters returning an experimental build. (#850)

## Documentation

- Document setting alternative STUN servers for MatrixRTC. (#851)

## Internal

- CI: Use Element customised `pyhelm3` dependency for running tests. (#848)


# ESS Community Helm Chart 25.10.3 (2025-10-31)

## Changed

- Update `example-default-enabled-components-values.yaml` to include MatrixRTC as it is enabled by default. (#516)
- Upgrade Element Web to v1.12.2.

  Highlights:
  - Improve handling of animated images.
  - Fix duration of voice message in timeline.
  - Improve keyboard navigation on invite dialog.

  Full Changelogs:
  - [v1.12.2](https://github.com/element-hq/element-web/releases/tag/v1.12.2)

  (#809)
- Update Element Admin to v0.1.8.

  Highlights:
  * Allow admins to generate personal access tokens for users
  * Fix the ESS version not loading after a refresh

  Full Changelogs:
  * [v0.1.5](https://github.com/element-hq/element-admin/releases/tag/v0.1.5)
  * [v0.1.6](https://github.com/element-hq/element-admin/releases/tag/v0.1.6)
  * [v0.1.7](https://github.com/element-hq/element-admin/releases/tag/v0.1.7)
  * [v0.1.8](https://github.com/element-hq/element-admin/releases/tag/v0.1.8)

  (#816, #843, #844)
- Update Chart metadata to enhance tooling like `renovate` and `artifacthub.io`. (#818)
- Update Synapse to v1.141.0.

  Highlights:
  * Update docker image to use Debian trixie as the base and thus Python 3.13
  * Allow using [MSC4190](https://github.com/matrix-org/matrix-spec-proposals/pull/4190) behaviour without the opt-in registration flag
  * Stabilize support for [MSC4326](https://github.com/matrix-org/matrix-spec-proposals/pull/4326): Device masquerading for appservices

  Full Changelogs:
  * [v1.141.0](https://github.com/element-hq/synapse/releases/tag/v1.141.0)

  (#826)
- Ensure there's at least 2 newlines at the end of the `haproxy.cfg` file. (#829)
- Upgrade Matrix Authentication Service to v1.5.0.

  Highlights:
  - Initial support for admins managing Personal Access Tokens for users using the Admin APIs.

  Full Changelogs:
  - [v1.5.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.5.0)

  (#830)
- Add 'Element Creations Ltd' copyright to every file. (#835)

## Fixed

- Postgres: Fix the ess-updater container do not have access to the local data directory. (#817)
- Prioritize `wellKnownDelegation.baseDomainRedirect.url` over `elementWeb.ingress.host`.

  Previously, whenever elementWeb was enabled, the url property was silently ignored instead of, as expected, taking precedence. (#819)
- Fix a Matrix compatible JSON response not being correctly sent when a Synapse backend is down. (#829)

## Documentation

- Values Fragments: Make `serverName` unique to 1 fragment. (#806)
- Matrix RTC: Document the SFU `CrashLoopBackOff` issue. (#825)

## Internal

- CI: New implementation of the configuration consistency checks. (#817, #831, #832, #833)
- CI: check that `matrix-tools` containers only ever set `args` and not `command`. (#820)
- CI: check that all changed files have copyright notices for the new Element legal entity. (#822)
- Update SPDX check script to handle multiple Copyright headers. (#822, #835)
- Allow cloning of the source repository on Windows. (#827)
- Rename `Removed` changelog sections to `Removed / Breaking Changes` and make more prominent. (#828)
- CI: test that all multi-line config files end up in cluster with a trailing newline. (#829)
- CI: adapt integration test cluster creation for latest pytest-kubernetes. (#841)


# ESS Community Helm Chart 25.10.2 (2025-10-16)

## Security

- Update Matrix Authentication Service to v1.4.1.

  This is a security release which includes a fix for [CVE-2025-62425](https://nvd.nist.gov/vuln/detail/CVE-2025-62425) / [GHSA-6wfp-jq3r-j9xh](https://github.com/element-hq/matrix-authentication-service/security/advisories/GHSA-6wfp-jq3r-j9xh), which affects servers using the local password database, starting MAS 0.20.0 and later. See the advisory for details.

  Full Changelogs:
  * [v1.4.1](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.4.1)

  (#813)

## Changed

- Upgrade Postgres Exporter to 0.18.1.

  Full Changelogs:
  - [0.18.0](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.18.0)
  - [0.18.1](https://github.com/prometheus-community/postgres_exporter/releases/tag/v0.18.1)

  (#812)


# ESS Community Helm Chart 25.10.1 (2025-10-15)

## Added

- List deprecations in `NOTES.txt` when running `helm install`/`helm upgrade`. (#796)
- Support overriding the default `imagePullPolicy` for every component by setting `image.pullPolicy`.

  Per-image overrides can be set by setting `<path.to>.image.pullPolicy` as before.

  If `image.pullPolicy` or per-image overrides aren't set `IfNotPresent` is used by default for images
  referenced by digest and `Always` is used by default images referenced by tag as previously. (#798)

## Changed

- Update Matrix Authentication Service to v1.4.0.

  Highlights:
  * Make it possible to allow password registration without email verification.
  * Add Admin API to finish individual sessions.

  Full Changelogs:
  * [v1.4.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.4.0)

  (#787)
- Ensure consistent captured headers in HAProxy log lines, between all HTTP request processing HAProxy frontends. (#788)
- Correct the handling of multiple X-Forwarded-For headers to Synapse.

  This may have exhibit itself as requests being incorrectly rate-limited by Synapse.

  The source IP logged by HAProxy is now always the IP connecting to HAProxy rather than
  a value extracted from the X-Forwarded-For header (if present). This is usually an IP
  for the ingress controller. (#788)
- Log the X-Forwarded-For header and stop logging the Referer header in HAProxy. (#788)
- Upgrade HAProxy to 3.2.

  Release notes:
  - [3.2](https://www.haproxy.com/blog/announcing-haproxy-3-2)

  (#790)
- Upgrade Element Admin to v0.1.4.

  Highlights:
  - Use authenticated media endpoints for thumbnails
  - Keep selected item when changing filters

  Full Changelogs:
  - [v0.1.4](https://github.com/element-hq/element-admin/releases/tag/v0.1.4)

  (#793)
- Inform chart users of the deprecations around `rtc.{use_external_ip,node_ip}` that happened in 25.9.1. (#796)
- Move the top-level `imagePullSecrets` list to `image.pullSecrets`.

  Anyone setting `imagePullSecrets` in their values files will see
  schema errors if they don't restructure this setting. (#798)
- Upgrade Synapse to v1.140.0.

  Highlights:
  - Add a new [Media Query by ID Admin API](https://element-hq.github.io/synapse/v1.140/admin_api/media_admin_api.html#query-a-piece-of-media-by-id) that allows server admins to query and investigate the metadata of local or cached remote media via the origin/media_id identifier found in a Matrix Content URI
  - Add experimental implementation of the `GET /_matrix/client/v1/rtc/transports` endpoint for the latest draft of [MSC4143: MatrixRTC](https://github.com/matrix-org/matrix-spec-proposals/pull/4143)

  Full Changelogs:
  - [v1.140.0](https://github.com/element-hq/synapse/releases/tag/v1.140.0)

  (#799)

## Fixed

- Fix templated `<component>.ingress.host` values not being rendered correctly in `NOTES.txt`. (#791)
- Fix the Matrix RTC SFU not restarting when user-provided configuration is set via `matrixRTC.sfu.additional.<name>.config`. (#805)

## Internal

- CI: simplify MatrixRTC PyTest with Synapse + Well-Knowns. (#785)
- Ensure all `kubectl` commands in `scripts/setup_test_cluster.sh` specify the context. (#789)
- CI: add a test that we don't have anything that looks like a template string in the rendered files. (#791)
- CI: check that all go files are formatted correctly as per `gofmt`. (#792)
- Run `gofmt` over `matrix-tools`. (#792)
- CI: Use poetry 2.x. (#794)
- CI: handle a user already existing in MAS across subsequent test runs. (#795)
- CI: recreate cached user access tokens when they're not valid (from a previous test run). (#795)
- CI: don't attempt to manage MAS user passwords if password login is disabled. (#795)
- CI: check that user-provided inline configuration changes a hash label on some workloads and thus restarts `Pods`. (#805)


# ESS Community Helm Chart 25.10.0 (2025-10-08)

## Added

- Add a validation check to make sure no component is sharing any postgres database. (#778)

## Changed

- Update Element Web to v1.12.1.

  Highlights:

  * Update Message Sound for Element
  * New Room List: Don't clear filters on space change
  * Rich Text Editor: Add emoji suggestion support

  Full Changelogs:
  * [v1.12.1](https://github.com/element-hq/element-web/releases/tag/v1.12.1)

  (#779)
- Upgrade Synapse to v1.139.2.

  Highlights:
  * Fix [`CVE-2025-61672`](https://www.cve.org/CVERecord?id=CVE-2025-61672) / [`GHSA-fh66-fcv5-jjfr`](https://github.com/element-hq/synapse/security/advisories/GHSA-fh66-fcv5-jjfr). Lack of validation for device keys in Synapse before 1.139.1 allows an attacker registered on the victim homeserver to degrade federation functionality, unpredictably breaking outbound federation to other homeservers.

  Full Changelogs:
  * [v1.139.1](https://github.com/element-hq/synapse/releases/tag/v1.139.1)
  * [v1.139.2](https://github.com/element-hq/synapse/releases/tag/v1.139.2)

  (#780, #783)

## Fixed

- Fix an issue where matrix-tools would fail to render configuration on containers restarts not causing a new pod cycle. (#771, #782)

## Documentation

- Add initial troubleshooting guide around `MISSING_MATRIX_RTC_FOCUS`. (#768)

## Internal

- CI: remove test exclusions relating to versions 25.9.1 or older. (#767)
- Add a documentation type to the changelog. (#768, #781)


# ESS Community Helm Chart 25.9.3 (2025-10-02)

## Fixed

- Fix Matrix RTC SFU manualIP setting so that it correctly propagates through. (#765)

## Internal

- CI: update Matrix RTC values files to cover STUN, Manual IP, and Node IP cases correctly. (#765)


# ESS Community Helm Chart 25.9.2 (2025-09-30)

## Added

- Introducing Element Admin, a user-friendly interface to manage your ESS deployment. This is default enabled, and you need to configure `elementAdmin.ingress.host` on upgrade, as well as create its DNS and TLS.

  ![Element Admin Screenshot](https://github.com/user-attachments/assets/ee37deb6-d7e4-422d-8026-af948fcb251d) (#743, #759, #762)

## Changed

- Define "matrix-tools" containers with "args" set instead of "command". (#738)
- Update Element Web to v1.12.0.

  Highlights:

  * Use the new room list by default
  * Automatically adjust history visibility when making a room private
  * Stop ringing and remove toast if another device answers a RTC call.

  Full Changelogs:
  * [v1.12.0](https://github.com/element-hq/element-web/releases/tag/v1.12.0)

  (#744)
- Allow overriding of the Matrix Authentication Service policy configuration via additional configuration. (#745)
- Remove `experimental.access_token_ttl` from the Matrix Authentication Service config as the need for it has gone. (#745)
- Upgrade Synapse to v1.139.0.

  Highlights:
  * Fix a performance regression related to the experimental Delayed Events ([MSC4140](https://github.com/matrix-org/matrix-spec-proposals/pull/4140)) feature.
  * Add experimental support for [MSC4308: Thread Subscriptions extension to Sliding Sync](https://github.com/matrix-org/matrix-spec-proposals/pull/4308) when [MSC4306: Thread Subscriptions](https://github.com/matrix-org/matrix-spec-proposals/pull/4306) and [MSC4186: Simplified Sliding Sync](https://github.com/matrix-org/matrix-spec-proposals/pull/4186) are enabled.
  * Update [MSC4190](https://github.com/matrix-org/matrix-spec-proposals/pull/4190) support to return correct errors and allow appservices to reset cross-signing keys without user-interactive authentication.
  * Fix bug where we did not send invite revocations over federation.

  Full Changelogs:
  * [v1.138.2](https://github.com/element-hq/synapse/releases/tag/v1.138.2)
  * [v1.139.0](https://github.com/element-hq/synapse/releases/tag/v1.139.0)

  (#752, #755)
- Update Matrix Authentication Service to v1.3.0.

  Highlights:
  * Add Admin API filter to search users by username.
  * Add Admin API to list upstream OAuth 2.0 providers.

  Full Changelogs:
  * [v1.3.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.3.0)

  (#753)
- Upgrade Matrix RTC SFU (LiveKit) to v1.9.1.

  Full Changelogs:
  * [v1.9.1](https://github.com/livekit/livekit/releases/tag/v1.9.1)

  (#758)

## Internal

- CI: disable initSecrets for test values files that are to use secrets defined in Helm or external secrets. (#748)
- CI: cover testing in-Helm secrets for MAS. (#751)
- CI: Add go cache while building matrix-tools. (#754)
- CI: use stable URL for auth_metadata check. (#756)


# ESS Community Helm Chart 25.9.1 (2025-09-17)

## Added

- MatrixRTC: Add `sfu.useStunToDiscoverPublicIP` and `sfu.manualIP` values to simplify networking configuration.

  **Warning:** In version 25.10, these values will override any manually set `rtc.external_ip` and `rtc.node_ip`
  configured through `sfu.additional` additional configuration. (#733)

## Changed

- Update Element Web to v1.11.112.

  Highlights:

  * Fix [CVE-2025-59161](https://www.cve.org/CVERecord?id=CVE-2025-59161) / [GHSA-m6c8-98f4-75rr](https://github.com/element-hq/element-web/security/advisories/GHSA-m6c8-98f4-75rr)

  Full Changelogs:
  * [v1.11.112](https://github.com/element-hq/element-web/releases/tag/v1.11.112)

  (#739)

## Internal

- Update the `matrix-stack` chart's `.helmignore` file to ignore Vim swap files. (#724)
- Update tests to grant MAS users with access to the Synapse admin API when requested. (#728)
- CI: Make sure tests fixtures errors are not silenced. (#729)
- CI: Raise an error if the pod is not ready when we want to run it. (#730)
- CI: Do not delete failed curl pods during metrics endpoints tests. (#732)
- Restart curl pods on failure when fetching metrics. (#737)


# ESS Community Helm Chart 25.9.0 (2025-09-10)

## Added

- Add `/_synapse/ess/version` to the Synapse ingress exposing the chart version and edition. (#715)

## Changed

- Turn on push notifications for encrypted messages (MSC4028) support by default. (#712)
- Update Element Web to v1.11.111.

  Highlights:

  * Remember whether sidebar is shown for calls when switching rooms
  * Fix room joining over federation not specifying `via`'s or using aliases

  Full Changelogs:
  * [v1.11.111](https://github.com/element-hq/element-web/releases/tag/v1.11.111)

  (#716)
- Upgrade Synapse to v1.138.0.

  Highlights:
  * Support for the stable endpoint and scopes of [MSC3861](https://github.com/matrix-org/matrix-spec-proposals/pull/3861) & co.

  Full Changelogs:
  * [v1.138.0](https://github.com/element-hq/synapse/releases/tag/v1.138.0)

  (#717)
- Update Matrix Authentication Service to v1.2.0.

  Highlights:
  * Translation updates

  Full Changelogs:
  * [v1.2.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.2.0)

  (#718)
- Use unique names for component configuration files, to prevent them from clashing against identically-named files in pods that deploy those components. (#723)

## Internal

- CI: Check labels values against validation regex. (#705)
- CI: Check PVC presence only for existing workloads. (#705)
- Fix typo in "jitter_delay" config keys used in CI tests. (#722)


# ESS Community Helm Chart 25.8.3 (2025-08-27)

### Changed

- Improvements to the ESS Community README. (#678)
- Improved the documentation around the values file required for external vs internal PostgreSQL servers. (#688)
- Update Matrix Authentication Service to v1.1.0.

  Highlights:

  * Support for stable Matrix native OIDC scopes

  Full Changelogs:
  * [v1.0.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.0.0)
  * [v1.1.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v1.1.0)

  (#689)
- Switch to stabilised Matrix Authentication Service <-> Synapse configuration.

  `matrixAuthenticationService.synapseOIDCClientSecret` has been removed from the values
  schema and must be removed from your values files if set. (#689)
- Upgrade Synapse to v1.137.0.

  Highlights:
  * Stabilise support for delegating authentication to Matrix Authentication Service
  * Add support for [MSC4293](https://github.com/matrix-org/matrix-spec-proposals/pull/4293) - Redact on Kick/Ban

  Full Changelogs:
  * [v1.136.0](https://github.com/element-hq/synapse/releases/tag/v1.136.0)
  * [v1.137.0](https://github.com/element-hq/synapse/releases/tag/v1.137.0)

  (#689)
- Update Element Web to v1.11.110.

  Highlights:

  * Show a blue lock for unencrypted rooms and hide the grey shield for encrypted rooms
  * Fix matrix.to links not being handled in the app

  Full Changelogs:
  * [v1.11.110](https://github.com/element-hq/element-web/releases/tag/v1.11.110)

  (#690)
- Support configuring a different cluster domain for internal Service references. (#692)
- Documentation: Email is not required any more to set up Let's Encrypt. (#704)

### Fixed

- Fix incorrectly routing unsupported room admin API requests to workers. (#685)
- Ensure Matrix RTC authoriser can contact itself in the test cluster. (#687)

### Internal

- Add dockerhub secrets to curl pods used in pytest. (#669)
- CI: Add Spell Checks in markdown documentation. (#696)


# ESS Community Helm Chart 25.8.2 (2025-08-21)

### Fixed

- Fix Helm >= 3.18.5 considering our schema invalid due to a repeated $id. (#682)


# ESS Community Helm Chart 25.8.1 (2025-08-11)

### Changed

- Update Element Web to v1.11.109.

  Highlights :
  - Add support for the new room version 12
  - Allow /upgraderoom command without developer mode enabled
  - Support for creator/owner power level
  - Various icons and visual changes

  (#663)
- Update Synapse to v1.135.2.

  Highlights :
  - This is the Synapse portion of the [Matrix coordinated security release](https://matrix.org/blog/2025/07/security-predisclosure/). This release includes support for [room version](https://spec.matrix.org/v1.15/rooms/) 12 which fixes a number of security vulnerabilities, including [CVE-2025-49090](https://www.cve.org/CVERecord?id=CVE-2025-49090).
  - The default room version is not changed. Not all clients will support room version 12 immediately, and not all users will be using the latest version of their clients. Large, public rooms are advised to wait a few weeks before upgrading to room version 12 to allow users throughout the Matrix ecosystem to update their clients.

  (#664)

### Internal

- CI: remove flakes in `test_routes_to_synapse_workers_correctly` by streaming logs from all HAProxy `Pods`, not just the current ones. (#654, #655)
- Speed-up the tests asserting the possibility not to create service accounts per components. (#659)
- CI: Fix external contributors CI runs not running properly. (#661)
- Add a helper to build synapse internal hostport in helm templates. (#662)


# ESS Community Helm Chart 25.8.0 (2025-08-06)

### Added

- Document how to configure k3s traefik timeouts. (#617)

### Changed

- Default Synapse to requiring TLS 1.2 or later.

  This can be overridden in additional configuration. (#609)
- Set Element X as app to be pointed to when accessing Element Web from a mobile browser. (#610)
- Document in CI values example that `deploymentMarkers` is default enabled. (#620)
- Upgrade Matrix Authentication Service to v0.20.0.

  Highlights:
  * Support receiving OpenID Connect Back-Channel Logout notifications
  * Support linking of upstream accounts to existing users when the localpart matches
  * Make email address lookups case-insensitive
  * Improve spec compliance of upstream OAuth 2.0 client auth methods

  Full Changelog:
  * [v0.19.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v0.19.0)
  * [v0.20.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v0.20.0)

  (#634)
- Upgrade `lk-jwt-service` to 0.3.0.

  Highlights:
  * Support restricting Matrix room creation to local homeserver only.
    Configure this through `matrixRTC.restrictRoomCreationToLocalUsers`. Default to false for now until clients support this new feature.

  Full Changelog:
  * [0.3.0](https://github.com/element-hq/lk-jwt-service/releases/tag/v0.3.0)

  (#635)
- Upgrade Element Web to v1.11.108.

  Highlights:
  * Allow Element Call to learn the room name
  * Save image on Ctrl/Cmd + S

  Full Changelog:
  * [v1.11.106](https://github.com/element-hq/element-web/releases/tag/v1.11.106)
  * [v1.11.107](https://github.com/element-hq/element-web/releases/tag/v1.11.107)
  * [v1.11.108](https://github.com/element-hq/element-web/releases/tag/v1.11.108)

  (#638)
- Introduce a `device-lists` worker for Synapse. (#639)
- Update worker capable paths for Synapse v1.135.0. (#639)
- Upgrade Synapse to v1.135.0.

  Highlights:
  * [MSC4267](https://github.com/matrix-org/matrix-spec-proposals/pull/4267) support - automatically forgetting rooms on leave
  * Advertise support for Matrix v1.12
  * Add ability to limit amount of media uploaded by a user in a given time period
  * Support arbitrary profile fields

  Full Changelog:
  * [v1.134.0](https://github.com/element-hq/synapse/releases/tag/v1.134.0)
  * [v1.135.0](https://github.com/element-hq/synapse/releases/tag/v1.135.0)

  (#639)
- Split the `receipts-account` worker type into `account-data` and `receipts` workers.

  If you've configured `synapse.workers.receipts-account` this is no longer valid and your configuration should be updated to
  setup `synapse.workers.account-data` and/or `synapse-workers.receipts` as appropriate. (#640)
- Remove support for `/.well-known/element/element.json`.

  It isn't used by clients of ESS Community.

  If you've set it, please remove `wellKnownDelegation.additional.element` from your values files. (#641)
- Source whether Synapse workers are single or scalable from the values rather than maintaining a list of single vs scalable workers. (#644)
- Source whether Synapse workers serve HTTP endpoints or have replication from other configuration to improve consistency of configuration. (#645)
- Update matrix-tools to 0.5.5. (#652)

### Fixed

- Synapse: fix requests being routed to initial-synchrotron incorrectly. (#632, #642, #643, #646)
- Fix incorrect routing for Matrix Authentication Service related Synapse Admin API paths during migration. (#639)

### Internal

- Refactor matrix-tools handling of subcommand. (#592)
- CI: change the comparision branch for the dyff job after the change to the source branch. (#602)
- Add the ability to regenerate a single file in `charts/matrix-stack/ci`. (#603)
- Add the ability to generate values files in `charts/matrix-stack/user_values` from `charts/matrix-stack/ci/fragments`. (#605)
- CI: just list manifests in that dyff that are added/deleted rather than any metadata about them. (#606)
- CI: improve testing of TLS certificates with intermediates. (#612)
- CI: handle `deploymentMarkers` not being enabled in various some PyTests. (#621)
- CI: remove `deploymentMarkers` from `{synapse,matrix-authentication-service}(-checkov)-values.yaml` as no extra values are required if deployment markers aren't enabled. (#621)
- CI: add `checkov` values file that covers all default enabled components. (#621)
- CI: sort list of `source_fragments` in CI values files. (#622, #623)
- CI: check automount service account policy against Job in tests. (#625)
- CI: refactor test users in integration tests. (#626)
- CI: fix flaking tests when checking upgrades. (#627)
- CI: in tests, wait for all replicasets to be ready before checking service endpoints and monitored pods. (#629)
- CI: in tests for pods to services labels match, skip pods part of a previous-generation replicaset. (#630)
- CI: fix warnings about wrong checkout action parameters. (#636)


# ESS Community Helm Chart 25.7.0 (2025-07-02)

### Changed

- Don't set `hostAliases` on the Synapse config job as it just operates on the config files. (#574)
- Upgrade Element Web to v1.11.105.

  Highlights:
  * Improvements to the new room list (in labs)
  * Support for custom message components via Module API

  Full Changelog:
  * [v1.11.105](https://github.com/element-hq/element-web/releases/tag/v1.11.105)

  (#575)
- Upgrade Synapse to v1.133.0.

  Highlights:
  * Add support for the [MSC4260 user report API](https://github.com/matrix-org/matrix-spec-proposals/pull/4260)

  Full Changelog:
  * [v1.133.0](https://github.com/element-hq/synapse/releases/tag/v1.133.0)

  (#577)
- Upgrade Matrix Authentication Service to v0.18.0.

  Full Changelog:
  * [v0.18.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v0.18.0)

  (#578)
- Document how to re-run integration tests from scratch. (#579)
- Better document uninstallation of, and the stores of state managed by the chart. (#585)
- Don't push chart OCI images for every PR. (#589, #591)
- Tweak changelog sections ordering. (#600)

### Fixed

- Fix Matrix RTC SFU `ServiceMonitor` not working. (#569)
- Fix Matrix Authentication Service not using the `hostAliases` set in the values. (#573)
- Fix Matrix RTC Authoriser not having default `hostAliases` values. (#573)
- Fix Postgres and Synapse Media `storageClassName` configuration not being respected.

  **Warning** Previously `synapse.media.storage.storageClass` and `postgres.storage.storageClass`
  were in the values file and associated schema. These values were accidentally silently ignored
  and all chart-managed `PersistentVolumeClaims` were constructed without `spec.storageClassName`
  set, using the cluster default `StorageClass`.

  The values file and associated schema have been updated so that the values are now
  `synapse.media.storage.storageClassName` and `postgres.storage.storageClassName`. The previous
  values are disallowed by the schema. Setting these values after the initial install could 
  cause the `PersistentVolumeClaims` to be recreated, with associated data-loss. Only set
  `synapse.media.storage.storageClassName` or `postgres.storage.storageClassName` on initial
  installation. (#582, #583)

### Removed

- Remove Matrix RTC Authoriser `ServiceMonitor` as the Authoriser has no metrics endpoint. (#569)
- Remove `hostAliases` support from Matrix RTC SFU as it doesn't make outbound requests. (#574)

### Internal

- CI: test that the default values includes stub settings (and thus comments) for various properties. (#573)
- CI: test that `hostAliases` are correctly set for all workloads that make outbound requests. (#573, #574)
- CI: improve the test cluster setup for Matrix RTC. (#579)
- CI: improve testing of chart managed `PersistentVolumeClaims`. (#582)
- CI: test nodeSelectors are appropriately configured. (#583)
- CI: simplify which commit we checkout. (#586)
- CI: switch to using `pull_request` triggers. (#586)
- CI: don't push artifacthub metadata on PRs. (#589)
- CI: be explicit about what permissions are workflow/job requires. (#589)
- CI: allow dyff job to work on forks. (#589, #594)
- Tests: don't check services matching labels against terminating pods. (#595, #598)
- Add `yamllint` ct dependency to poetry.toml. (#596)
- Prepare for 25.7.0 release. (#597)
- CI: run the preview-changelog job on main and manually as well as PRs. (#599)


# ESS Community Helm Chart 25.6.2 (2025-06-19)

### Fixed

- matrix-tools: Skip any completed pods when scaling down synapse pods in syn2mas migration. (#546)
- Fix Matrix RTC's SFU constructing an invalid Service if given too wide a nodePort range. (#549)
- Fix comments around the image tag and digest in the values file. (#553)
- Fix certificate name inconsistencies between setup docs and values file fragments. (#555)
- Fix MatrixRTC RTCSession Error if a `push-rules` Synapse worker is enabled. (#557)
- Fix `extraEnv` with duplicate keys not being correctly merged. (#559)
- Document the need for removal of generated secrets & deployment marker configmap when uninstalling. (#567)

### Changed

- Omit the UDP port range metadata for Matrix RTC's SFU if the range is larger than 100 ports. (#549)
- Remove warning about deprecated `prometheus_port` config value in Matrix RTC SFU. (#550)
- Upgrade Matrix RTC SFU to v1.9.0.

  Full changelogs:
  * [v1.8.0](https://github.com/livekit/livekit/releases/tag/v1.8.0)
  * v1.8.1 - no changelog
  * v1.8.2 - no changelog
  * [v1.8.3](https://github.com/livekit/livekit/releases/tag/v1.8.3)
  * [v1.8.4](https://github.com/livekit/livekit/releases/tag/v1.8.4)
  * [v1.9.0](https://github.com/livekit/livekit/releases/tag/v1.9.0)

  (#552)
- Document `extraEnv` in `values.yaml` for every workload. (#559)
- Consistently handle user provided `extraEnv` versus chart configured `env`.

  Chart configured `env` should win. (#559)
- Upgrade Matrix Authentication Service to v0.17.1.

  Highlights:
  * Support Registration Tokens

  Full changelog:
  * [v0.17.0](https://github.com/element-hq/matrix-authentication-service/releases/tag/v0.17.0)
  * [v0.17.1](https://github.com/element-hq/matrix-authentication-service/releases/tag/v0.17.1)

  (#564)
- Upgrade Element Web to v1.11.104.

  Highlights:
  * Implement [MSC4155](https://github.com/matrix-org/matrix-spec-proposals/pull/4155) invite filtering
  * Add `/share?msg=` endpoint using the forward message dialogue

  Full changelog:
  * [v1.11.104](https://github.com/element-hq/element-web/releases/tag/v1.11.104)

  (#565)
- Upgrade Synapse to v1.132.0.

  Highlights:
  * Implement [MSC4155](https://github.com/matrix-org/matrix-spec-proposals/pull/4155) invite filtering
  * Successful requests to `/_matrix/app/v1/ping` will now force Synapse to reattempt delivering transactions to appservices.

  Full changelog:
  * [v1.132.0](https://github.com/element-hq/synapse/releases/tag/v1.132.0)

  (#566)

### Internal

- CI: Test upgrades against the nearest reachable tag and not the most recently created. (#547)
- CI: Enhance dyff jobs output to print yaml manifests in a single block code. (#548)
- Ensure example `NodePort` values use ports within `kind`'s `NodePort` range. (#551)
- Run integration tests with `kind` 0.29.0. (#563)


# ESS Community Helm Chart 25.6.1 (2025-06-10)

### Security

- Upgrade Element Web to v1.11.103 for GHSA-x958-rvg6-956w.

  Resolves GHSA-x958-rvg6-956w
  * Check the sender of an event matches owner of session, preventing sender spoofing by homeserver owners.

  (#541)

### Added

- Add support for Syn2Mas migration. See `matrixAuthenticationService.syn2mas` documentation in values file for more information. (#454, #527)

### Changed

- Name secrets mounted based on a hash of their names instead of an index. (#519)
- `matrixRTC.sfu.additional` now uses the same `additional` properties schema as Matrix Authentication Service and Synapse.

  Values can be specified inline:
  ```yaml
  matrixRTC:
    sfu:
      additional:
        your-config.yaml: |
          example: value
  ```

  Or referencing an existing `Secret` in-cluster:
  ```yaml
  matrixRTC:
    sfu:
      additional:
        another-config.yaml:
          configSecret: "{{ $.Release.Name }}-mrtc-external"
          configSecretKey: config
  ```

  Setting `matrixRTC.sfu.additional` to a string value is no longer supported or allowed. (#529, #535)
- matrix-tools: Update to 0.5.2 to support syn2mas migration command. (#532, #534)

### Internal

- CI: Dont pass `go-version` to golanglint-ci action. (#521)
- CI: Truncate added files in dyff comment. (#523)
- CI: Test chart upgrades. (#524)
- CI: Run mypy against integration tests. (#525)
- CI: Add a test to assert labels key length. (#528)
- CI: Expect 429s to happen on chart version upgrade tests. (#530)
- CI: Fix an internal issue where aiohttp expected errors were not retried. (#531)
- Rename the templates for Matrix RTC Authorisation Service for clarity. (#533)
- CI: Test that podAntiAffinity for Deployments is not strict anti-affinity. (#536, #537)
- CI: Verify podAntiAffinity against kubeconform. (#540)
- Don't send set changelog entries in the artifacthub metadata. (#542)
- Reorder changelog sections. (#544)


# ESS Community Helm Chart 25.6.0 (2025-06-05)

### Added

- Add a new `deploymentMarkers` job which prevent users from accidentally breaking their setup by choosing incompatible values. (#487)
- Add a `NOTES.txt` for some post-setup messages. (#491, #509)
- Add support for Matrix Authentication Service replicas. (#515)
- Add support for configuring replicas of the `matrix-rtc-authorization-service`. (#515)

### Changed

- Improve the validation that for every image the tag and/or the digest is set. (#484)
- Improve the validation on set properties for external Postgreses. (#485)
- Add example config for Nginx reverse proxy. (#486)
- Restrict some Synapse worker names such that release_names can be 29 characters long. (#494)
- Improve validation messages for values that are templated. (#497)
- Rename `synapse-check-config-hook` to `synapse-check-config` for consistency with `init-secrets` and `deployment-markers`. (#501)
- Upgrade Synapse to v1.131.0.

  Highlights:
  - Add msc4263_limit_key_queries_to_users_who_share_rooms config option as per MSC4263.
  - Add option to allow registrations that begin with `_`.
  - Add support for calling Policy Servers (MSC4284) to mark events as spam.

  (#511)
- Upgrade Element Web to v1.11.102.

  Highlights:
  - Modernize the recovery key input modal.
  - General enhancements of the new room list (sorting, filtering, etc.).
  - Prompt the user when key storage is unexpectedly off.

  (#512)
- Configure Synapse appropriately for Element Call when matrixRTC is enabled. (#513)
- Set deployments `maxUnavailable` to 0 if it has only one replicas. (#515)
- Pull Synapse from ghcr.io/element-hq/synapse rather than the legacy repository on Docker Hub. (#517)
- Pull Element Web from ghcr.io/element-hq/element-web rather than the legacy repository on Docker Hub. (#518)

### Fixed

- Fix routing to the initial-synchrotron worker in HAProxy. (#494)
- Ensure the names of Secrets in volume/volumeMounts don't have names that are too long. (#495)
- Fix initial-synchrotron paths not falling back to main if the worker is unavailable. (#508)
- Matrix RTC: Set proxy timeout and enforce disabled buffering `nginx-ingress` `controllerType` annotations if SFU is enabled. (#514)

### Internal

- Add tests to verify that `additional.config/configSecret/configSecretKey` is properly being used. (#483)
- Make it easier to write manifest tests where sub-components and sidecars read values from their parent component. (#484)
- Refactor to use a common helper for `render-config` additional mechanism. (#488)
- Improve error messages in pod images manifest test. (#492)
- Simplify manifest tests by making template_to_deployable_details an import not a fixture. (#492)
- Use internal render-config helper for the SFU keys.yaml generation. (#493)
- Validate manifest name lengths in tests. (#494)
- Validate that workload selectors match the labels in the template. (#496)
- Validate that covering manifests are named consistently with what they cover. (#496)
- Validate manifests set the namespace correctly. (#496)
- Consistently use template_id helper for identifying manifests. (#500)
- Unpin from Helm 3.17.3 after https://github.com/helm/helm/issues/30878 / https://github.com/helm/helm/issues/30880 are fixed. (#502)
- CI: Enhance dyff comment formatting. (#510)


# ESS Community Helm Chart 25.5.1 (2025-05-23)

### Changed

- Make probe defaults explicit. (#433)
- Replace the use of initialDelaySeconds in default probes with adjustments to the startupProbes. (#434)
- Document Synapse's Redis extraEnv property in values.yaml. (#458)
- Remove wellKnownDelegation.ingress.host from values.yaml as serverName is used for the well-known Ingress. (#467)
- Synapse: Upgrade from v1.129.0 to v1.130.0.

  Highlights :
  - Add an Admin API endpoint GET /_synapse/admin/v1/scheduled_tasks to fetch scheduled tasks.
  - Add config option user_directory.exclude_remote_users which, when enabled, excludes remote users from user directory search results.
  - Add support for handling GET /devices/ on workers.
  - Fix a longstanding bug where Synapse would immediately retry a failing push endpoint when a new event is received, ignoring any backoff timers.
  - Fix to pass leave from remote invite rejection down Sliding Sync.

  Full Changelog: https://github.com/element-hq/synapse/releases/tag/v1.130.0

  (#472, #479)
- Element Web: upgrade from v1.11.100 to v1.11.101.

  Highlights:
  * Improve identity reset UI

  Full Changelog: https://github.com/element-hq/element-web/releases/tag/v1.11.101

  (#475)
- Postgres: Pretty print internal postgres env variables. (#476)

### Fixed

- CI: Make sure that released versions follow the semver semantics. (#469, #474)

### Internal

- Fix some values files being accidentally skip in the manifest tests. (#465)
- Update manifest tests so that the components under test don't need to be enumerated. (#465)
- Move job validating copyright date header into distinct workflow job. (#466)
- Pin to Helm 3.17.3 in the integration tests. (#468)
- Rename exemple values files named `*-test-postgres-*` to `*-postgres-*`. (#470)
- Add an internal test to check that the kubernetes volume name is not too long. (#471)
- Add a CI job to preview the changelog for the next release. (#473)
- Correctly manage the copyright date header line for Chart.yaml. (#474)
- Add manifest test to ensure YAML/JSON written to `ConfigMaps` and `Secrets` is valid. (#480)


# ESS Community Helm Chart 25.04.01 (2025-05-16)

### Changed

- The ESS Community Helm Chart now uses a new versioning scheme, time-based : `YY.MM.XX`. (#455)

### Fixed

- Fix built-in Element Web not being allowed to be overridden. (#456)

### Internal

- Improve the reliability of the ServiceMonitor tests. (#452)
- Add manifest test to confirm that all Pods have configurable resources. (#453)
- Make it easier to test manifests for Synapse workers. (#453)


# ESS Community Helm Chart 0.12.0 (2025-05-16)

### Changed

- Allow configuration of thresholds and frequencies for all startupProbes. (#430)
- Allow configuration of thresholds and frequencies for all readinessProbes. (#430)
- Ensure Synapse's Redis has a startupProbe. (#435)
- Ensure all Postgres containers have a startupProbe. (#435)
- Ensure HAProxy has a startupProbe when Synapse isn't enabled. (#437)
- Allow configuration of thresholds and frequencies for all livenessProbes. (#445)
- Matrix RTC Authorizer is now named Matrix RTC Authorisation Service. (#446)
- Minor quick setup docs fixes and improvements. (#448)

### Fixed

- Fix Synapse per-worker resource overrides not being respected. (#438)
- Fix required message when matrix-tools image tag is missing in MAS templates. (#441)

### Internal

- Add a job to compare the generated templates between source and target branches in PRs. (#431, #436, #443, #444, #447, #450)
- MAS: Fix schema schema method calls do not need to respecify default keys values. (#432)
- Fix pytest CA was re-generated on every pytest run, preventing tests in local browsers. (#442)
- Check files copyright dates in CI. (#449)


# ESS Community Helm Chart 0.11.3 (2025-05-08)

### Changed

- Upgrade to Synapse v1.129.0. (#427)
- Upgrade to Matrix Authentication Service 0.16.0. (#427)
- Update Element Web to v1.11.100. (#428)


# ESS Community Helm Chart 0.11.2 (2025-05-06)

### Changed

- matrix-tools: Update Go to 1.24. (#405)
- matrix-tools: Update to 0.3.5. (#407)
- Update Architecture diagram. (#408)
- Upgrade to Matrix Authentication Service 0.15.0. (#412)
- Matrix Authentication Service: perform database migration with an init container, instead of on the startup of the main container. (#416)
- HAProxy: Use ACLs instead of `backup` for synapse main worker fallback. (#417)
- Add extraEnv support to HAProxy, Synapse Redis, Postgres Exporter and Init Secrets so that all components support it. (#421)

### Fixed

- Fix typo in Matrix Authentication Service additional comment docs. (#422)

### Internal

- Type check manifest tests. (#409)
- Use released version of pytest-asyncio-cooperative. (#411)
- Make scripts executable. (#415)
- Fix ServiceAccount manifest being unreliable. (#418)
- Fix typo in integration test utility function. (#419)
- All varying of values for sidecars in manifest tests. (#420)


# ESS Community Helm Chart 0.11.1 (2025-04-29)

### Changed

- HAProxy: Return 405 on POST, PUT and DELETE requests on well-known files. (#398)
- Make it possible to configure the Helm keep/delete resource-policy for PersistentVolumeClaims and default to keeping them. (#399)

### Fixed

- Fix merging of boolean in configurations. (#395)
- Synapse: Fix missing `federation-inbound` worker from values schema. (#404)

### Internal

- Add a test for running Matrix RTC on its own. (#396)


# ESS Community Helm Chart 0.11.0 (2025-04-25)

### Changed

- Ensure that all managed Pods have the same labels as their parent Deployment/StatefulSet/Job (apart from the helm.sh/chart label). (#379)
- Move Postgres config/secret hashes to labels for consistency with all other components. (#380)
- Enforce a common format for k8s.element.io labels across components. (#380)
- Extract Synapse config into template files like other config. (#381)
- Ensure app.kubernetes.io/version labels are properly escaped & restricted. (#386)
- Update matrix-tools dependencies and release 0.3.4. (#393)

### Fixed

- Fix chart upgrade causing a restart of the whole stack. (#373)
- Fix `helm.sh/chart` label size with dev builds. (#385)

### Internal

- Make sure `serverName` can be templatized in Synapse and ElementWeb config. (#387)
- Run manifest tests in parallel. (#388)
- Dynamically find integration tests to run. (#388)
- Synapse: Make sure postgres host can be templatized. (#390)
- Add tests to check that containers env values is a string. (#391)


# ESS Community Helm Chart 0.10.1 (2025-04-16)

### Added

- Matrix Authentication Service: Allow to setup without enabling auth delegation in Synapse using `matrixAuthenticationService.preMigrationSynapseHandlesAuth`. (#371)

### Changed

- Upgrade Element Web to 1.11.97. (#363)
- Add caching headers for Element Web as per upstream. (#363)
- Upgrade Synapse to 1.128.0. (#365)
- Synapse: Longer startup probes for single workers. (#366)
- Correct docs as `setup_test_cluster.sh` no longer manages a Postgres directly, the chart installs it. (#369)
- Synapse: Make health listener resource name explicit. (#374)
- Synapse: Add trailing slash to public_baseurl. (#375)

### Fixed

- Fix `topologySpreadConstraints` `selectorLabel.matchLabels` keys could not be nuked. (#367)
- Fix Synapse default topologySpreadConstraints not matching pod labels. (#367)

### Internal

- Add tests to verify that template rendering is idempotent. (#372)


# ESS Community Helm Chart 0.10.0 (2025-04-09)

### Added

- Add matrixRTC backend deployment. (#343)

### Fixed

- matrix-tools: Fix rendered file permissions, from 664 to 440. (#343, #350)
- Fix Matrix Authentication Service Deployment missing resources. (#359)


# ESS Community Helm Chart 0.9.0 (2025-04-04)

### Added

- Synapse: Allow to inject appservices registration from secrets. (#331)
- Document how to migrate from existing installations. (#333)
- Add an example for Apache2 to the reverse proxy documentation in the README. (#344)

### Changed

- Improved README.md structure and content. (#303)
- Enable TLS by default on all ingresses. This can be disabled using `tlsEnabled: false` globally or per ingress. (#348)

### Deprecated

- `synapse.appservices[].registrationFileConfigMap` is now `synapse.appservices[].configMap`. (#331)

### Fixed

- Synapse/Matrix Authentication Service: Fix shared OIDC secret when init secret is disabled. (#336)
- Postgres password: Generate only required passwords. (#342)
- Synapse: Use consistenly the hostname of the pod as worker names. (#346)

### Internal

- Fix artifacthub chart versions list. (#334)
- Enhance secrets path detection consistency with render-config containers. (#338)


# ESS Community Helm Chart 0.8.0 (2025-03-27)

### Changed

- Upgrade Element Web to 1.11.96. (#329)

### Fixed

- Fixed Helm template for Synapse deployment not properly configuring appservice registration file path. (#326)

### Security

- Synapse: Update to v1.127.1 for CVE-2025-30355 fix. (#328)


# ESS Community Helm Chart 0.7.3 (2025-03-25)

### Added

- Configure well-known to use Element LiveKit by default. (#306)

### Changed

- Upgrade to Synapse 1.126.0. (#302)
- Update file licenses to prepare for public release. (#304)
- Matrix Authentication Service does not need to prune database anymore, OIDC providers are being disabled instead. (#307)
- Make it possible to provide additional command line arguments to Synapse. (#309)
- Have Synapse load Matrix Authentication Service shared secrets from files. (#309)
- Update matrix-tools to 0.3.2. (#322)

### Fixed

- matrix-tools: Various internal fixes after upgrading linter. (#323)

### Internal

- Don't automatically trust matrix-org or element-hq GitHub actions. (#308)
- Validate the chart uses path options in Synapse where possible. (#309)
- Group minor version and patch version dependabot updates. (#319)


# ESS Community Helm Chart 0.7.2 (2025-03-18)

### Added

- Added documentation for a quick bootstrap setup. (#210)
- Add `ingress.controllerType` field to apply automatic behaviours depending on ingress controller. Supports `ingress-nginx` only for now. (#281)

### Changed

- Disable immediate redirect to Matrix Authentication Service in Element Web. (#266)
- matrix-tools is now a public image. (#267)
- Update the init-secrets job to use the common Pod spec helper so that its behaviour is consistent with all other components. (#283)
- Bump matrix-tools to 0.3.1. (#300)

### Fixed

- Avoid to mount unused generated secrets in internal postgres container. (#260)
- Fix the wrong labels being applied to the Synapse Config Check Hook Job. (#270)
- Fixing missing type from the Postgres Secret. (#271)
- README: Fix broken internal links and missing `ess` namespace argument. (#286)

### Internal

- Support running manifest tests with multiple components. (#272)
- Speed up the manifest test runs. (#273)
- Manifests tests: handle noqa at the mount key level. (#274)
- CI: Update kind to 0.27.0. (#275)
- Enhance helm helper for ingress tls section. (#280)
- Test that ServiceMonitors aren't created when the ServiceMonitor CRD isn't present in cluster. (#282)
- CI: Use hash-pinning for third-parties github actions. (#284)
- Make kubeconform aware of ServiceMonitor CRDs. (#285)
- Run kubeconform in strict mode to catch additional unexpected properties. (#285)
- Add linting of our GitHub actions. (#288)
- Remove orphan GitHub actions runner image. (#289)


# ESS Community Helm Chart 0.7.1 (2025-03-07)

### Fixed

- Docs: Fix Architecture diagram wrong link between HAProxy & MAS. (#259)
- Fix secret names when using in-helm values. (#262)

### Internal

- ct-lint.sh : Run the check about $ forbidden in .tpl files. (#261)


# ESS Community Helm Chart 0.7.0 (2025-03-07)

### Added

- Redirect on the serverName domain to the chat app unless it is a well-known path. (#231)
- Support QR code login when MAS is enabled. (#232)
- Synapse: Add a config check as Helm hook. (#238)
- Document deployment Architecture in `docs/ARCHITECTURE.md`. (#239)
- Support passing extra environment variables to Element Web. (#247)
- Allow configuration of Synapse's `max_upload_size` via Helm values. (#251)

### Changed

- Upgrade to Postgres Exporter 0.17.0 for better Postgres 17 compatibility. (#230)
- Be consistent about replicas for components. (#241)
- Rename instances to replicas for Synapse workers to be consistent with other components. (#242)
- Ensure all managed `Secrets` set their `type`. (#243)
- Ensure all ports have names. (#244)
- Update CI values files so they can be used as examples for the new users. (#245)
- Don't gate enabling presence in Synapse on having a presence writer worker, use the Synapse defaults and allow easy configuration. (#252)
- ElementWeb additional config now expect multiple subproperties. (#254)
- Improve credential validation. (#255)

### Fixed

- Fix an issue where postgres port could be missing when waiting for db. (#233)
- Fixed recent Element Web versions failing to start when running with GID of 0. (#247)
- Fix Secret name in the config check job for the Postgres password when provided in the Helm values file. (#248)
- Fix incorrect missing context error messages from some configuration files. (#250)

### Internal

- Allow to call tpl in well-known .ingress.host elementWeb redirect. (#240)
- Run integration pytests with GID 0 to detect some read-only filesystem issues. (#247)
- Add test to verify that hook-weights are properly configured. (#249)
- Extract Matrix Authentication Service env vars for rendering into a helper. (#253)


# ESS Community Helm Chart 0.6.1 (2025-02-21)

### Added

- Support the push-rules stream writer worker in Synapse. (#228)

### Changed

- Update Synapse worker paths support for 1.124.0. (#228)

### Fixed

- Fix HAProxy not starting with some combinations of Synapse workers. Regression in 0.6.0. (#228)


# ESS Community Helm Chart 0.6.0 (2025-02-21)

### Added

- Add support to deploy Matrix Authentication Service. (#132)
- Add an init-secrets job that will prepare internal secrets automatically if they are not provided by the user. (#142)
- Synapse: if SigningKey is not provided, it is now automatically generated. (#146)
- Added the ability to generate the registration shared secret if no value or external Secret is configured. (#163)
- Add internal PostgreSQL database. (#172)
- Config ElementWeb automatically for best Matrix Authentication Service integration. (#194)
- Publish the chart on artifact-hub.io. (#213)
- Add a value to automatically configure CertManager on all ingresses. (#217)

### Changed

- Project name is now ESS Community Helm Chart instead of Element Community Helm Chart. (#141)
- Update READMEs to improve the user on-boarding experience. (#167)
- Support arm64 in matrix-tools image. (#170)
- Update Synapse to v1.124.0. (#179)
- Update Element Web to v1.11.92. (#180)
- Refactor synapse pod to be compatible with minimal container images. (#207)
- Upgrade to Matrix Authentication Service 0.14.0. (#209)
- Configure Element Web for location sharing. (#215)
- Configure Element Web to submit RageShakes. (#215)
- Set the LD_PRELOAD environment variable only in containers that run Synapse. (#218)
- ElementWeb "additional" value now expect a json string. (#219)
- HAProxy: Return 429 error code as Matrix Json format. (#220)
- Improve Synapse HTTP request handling when Synapse processes are restarting. (#225)

### Fixed

- Fixed version label on well-known delegation templates. (#143)
- Fixed the HAProxy Service being headless rather than ClusterIP. (#144)
- Fix missing labels on the Pod created by the initSecret Job. (#156)
- Hard-code the org.opencontainers.image.licenses label be accurate. (#168)
- Fix Matrix Authentication Service render-config container was lacking extraEnv. (#199)
- Fix typo in postgresql values documentation. (#206)
- Postgres: Fixed duplicated ports in statefulset. (#208)
- Postgres: Fix an issue where initialization would fail to happen properly. (#221)
- Fix an issue where HAProxy would be ready despite not having any backend ready to answer. (#224)

### Internal

- Add tests that all manifests have expected labels. (#143)
- Add test that all StatefulSets have headless Services associated with them. (#144)
- Dev dependency updates, include Jinja security. (#145)
- Add gotestfmt in golang CI tests. (#147)
- Pytest: Build matrix-tools in test fixtures. (#148)
- Disable initSecrets in pytests which do not need it. (#149)
- Simplify checkov and kubeconform checks in CI. (#150)
- Use a dynamic Helm release name in the manifest tests. (#151)
- Fix manifest tests issues with shared components, specifically initSecrets. (#152)
- Only build matrix-tools image when necessary. (#153)
- MAS: Make sure legacy auth paths point to MAS service. (#154)
- Add a manifest tests to check pullSecrets list content. (#155)
- Support synthesising Secrets for external and generated Secrets. (#156)
- Use a helper to generate synapse matrix-tools env var. (#157)
- For components with Secrets, always test generated, Helm inlined and external Secrets. (#159)
- Assemble the CI values files from fragments to reduce c/p'ing and make it easy to see the purpose of some values. (#159)
- Reduce retries on HTTP Post/Get in integration tests. (#161)
- Fix local builds of matrix-tools not being available to pytest. (#162)
- Dont print failed yaml with matrix-tools without `DEBUG_RENDERING` enabled. (#164)
- Minor fix in secrets consistency manifest test when a list contains strings. (#165)
- Integration tests: Enhance handling of ingresses readiness. (#166)
- Setup dependabot to manage GHA, go.mod and Poetry deps. (#169)
- matrix-tools: Internal commands handling refactoring. (#171)
- Fix GitHub Actions dependabot config. (#178)
- Sort the keys in values files assembled from fragments. (#186)
- CI values: Do not define `initSecrets` `postgres` in tests, their behaviour depends on other components presence. (#188)
- CI values files: Dont nullify secret/secretKey. (#189)
- Tests: verify mounts and & configs consistency. (#192)
- Better handling of chart values inconsistencies and test it in CI. (#193)
- Matrix-Tools CI: Move Write permissions to push job. (#202)
- Move CI to public github runners. (#204)
- CI: Fix potential security injection. (#205)
- Improve Synapse values files fragments. (#211)
- Fix CI not detecting issues introduced by PRs. (#212)
- Tests: Improve endpoints status verifications. (#226)


# ESS Community Helm Chart 0.5.0 (2025-01-30)

### Added

- Add a matrix-tools image to handle dynamic config build and other chart features. (#131)
- Add support for .well-known/matrix/support in Well Known Delegation. (#133)
- Add the possibility to quote substituted env variable from synapse config. (#137)

### Internal

- Remove towncrier newsfragments after release. (#130)
- Correct SHA used in dev builds to match the commit sha. (#134)
- Make sure matrix-tools is part of ess-helm namespace. (#135)


# ESS Community Helm Chart 0.4.1 (2025-01-23)

### Added

- Add changelog to releases. (#118)
- Document the behaviour common sections of the values file in the README. (#126)

### Fixed

- Fix an issue where the secret key was wrong when using synapse.postgres.value. (#119)
- Fixed an issue with changelogs generation. (#121)

### Internal

- Enhance tests to ensure that secrets mounted in configmaps point to existing mounted secret keys. (#120)
- Tests: Ensure volumes mounts point to existing volumes names. (#122)
- CI: improve licensing checks. (#123)
- Tests: Verify that we can find secrets in env variables. (#124)
- Add internal towncrier change category. (#127)
