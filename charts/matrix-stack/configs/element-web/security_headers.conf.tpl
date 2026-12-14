{{- /*
Copyright 2025 New Vector Ltd
Copyright 2025-2026 Element Creations Ltd

SPDX-License-Identifier: AGPL-3.0-only
*/ -}}

{{- $root := .root -}}
{{- with required "configs/element-web/security_headers.conf.tpl missing context" .context -}}

{{- range $header, $value := .headers }}
add_header {{ $header }} {{ $value | quote }};
{{- end }}
{{- end }}
