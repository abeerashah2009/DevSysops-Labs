{{- define "bookstore.fullname" -}}
{{- printf "%s-bookstore" .Release.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "bookstore.selectorLabels" -}}
app.kubernetes.io/name: bookstore
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}

{{- define "bookstore.labels" -}}
{{ include "bookstore.selectorLabels" . }}
app.kubernetes.io/version: {{ .Values.image.tag | quote }}
app.kubernetes.io/managed-by: {{ .Release.Service }}
helm.sh/chart: {{ printf "%s-%s" .Chart.Name .Chart.Version }}
{{- end -}}
