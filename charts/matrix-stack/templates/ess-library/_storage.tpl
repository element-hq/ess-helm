{{- /*
Copyright 2026 Element Creations Ltd

SPDX-License-Identifier: AGPL-3.0-only
*/ -}}

{{- /* Returns "true" if the chart should construct a PersistentVolumeClaim for the given storage configuration */ -}}
{{- define "element-io.ess-library.storage.constructPvc" -}}
{{- $root := .root -}}
{{- with required "element-io.ess-library.storage.constructPvc missing context" .context -}}
{{- if not (or .existingClaim .existingVolume) -}}
true
{{- end -}}
{{- end -}}
{{- end -}}

{{- /* Renders the Pod volume for the given storage configuration: existingVolume, existingClaim or the chart's own PersistentVolumeClaim */ -}}
{{- define "element-io.ess-library.storage.volume" -}}
{{- $root := .root -}}
{{- with required "element-io.ess-library.storage.volume missing context" .context -}}
{{- $storage := required "element-io.ess-library.storage.volume context missing storage" .storage -}}
{{- $volumeName := required "element-io.ess-library.storage.volume context missing volumeName" .volumeName -}}
{{- $defaultClaimName := required "element-io.ess-library.storage.volume context missing defaultClaimName" .defaultClaimName -}}
- name: {{ $volumeName | quote }}
{{- if $storage.existingVolume }}
{{- toYaml $storage.existingVolume | nindent 2 }}
{{- else }}
  persistentVolumeClaim:
    claimName: {{ tpl ($storage.existingClaim | default $defaultClaimName) $root }}
{{- end }}
{{- end -}}
{{- end -}}
