---
title: {{ .Title | jsonify (dict "noHTMLEscape" true) }}
{{- if not .Date.IsZero }}
date: {{ .Date.Format "2006-01-02" }}
{{- end }}
lang: {{ .Lang }}
{{- with .Params.are_stage }}
are_stage: {{ . | jsonify (dict "noHTMLEscape" true) }}
{{- end }}
{{- with .Params.companion_skill }}
companion_skill: {{ . | jsonify (dict "noHTMLEscape" true) }}
{{- end }}
{{- with .Description }}
description: {{ . | jsonify (dict "noHTMLEscape" true) }}
{{- end }}
canonical_url: {{ .Permalink | jsonify (dict "noHTMLEscape" true) }}
{{- with .OutputFormats.Get "MARKDOWN" }}
markdown_url: {{ .Permalink | jsonify (dict "noHTMLEscape" true) }}
{{- end }}
---
{{- $raw := strings.TrimSpace .RawContent }}
{{- if eq .Lang "zh" }}
  {{- $raw = replaceRE `(\]\([^)\s]+/)index\.zh\.md(#[^)\s]*)?\)` "${1}index.md${2})" $raw }}
{{- end }}
{{- if not (strings.HasPrefix $raw "# ") }}

# {{ .Title }}
{{- end }}

{{ $raw }}
