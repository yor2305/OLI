# Stitch MCP para OpenCode

## Estado

Stitch MCP esta configurado como MCP local en `opencode.jsonc` mediante:

```text
.opencode/scripts/stitch-proxy.ps1
```

## Causa del 401 observado

El paquete `@_davideast/stitch-mcp` acepta `STITCH_API_KEY` y `STITCH_ACCESS_TOKEN`, pero el SDK prefiere `STITCH_API_KEY` si existe. La API MCP de Stitch respondio:

```text
API keys are not supported by this API. Expected OAuth2 access token or other authentication credentials that assert a principal.
```

Por tanto, un proceso MCP iniciado con `STITCH_API_KEY` heredado usa API key y falla, aunque OAuth este configurado correctamente.

## Correccion aplicada

El wrapper `.opencode/scripts/stitch-proxy.ps1` elimina `STITCH_API_KEY` antes de generar `STITCH_ACCESS_TOKEN` con el gcloud empaquetado de Stitch.

## Validacion

Ejecutar:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .opencode/scripts/stitch-doctor.ps1
```

Resultado esperado:

```text
Stitch API: Healthy (200)
All checks passed!
```

En Windows, el CLI puede imprimir despues una asercion `UV_HANDLE_CLOSING`. El script `stitch-doctor.ps1` considera la validacion exitosa si `All checks passed!` aparece, porque la API ya respondio `Healthy (200)` antes de ese cierre ruidoso del proceso.

Tambien se valido que, simulando una `STITCH_API_KEY` heredada, al removerla y usar OAuth el CLI de Stitch puede listar herramientas MCP correctamente.

## Importante

OpenCode carga la configuracion MCP al iniciar y no reinicia servidores MCP locales en caliente. Despues de cambiar scripts/configuracion MCP, cerrar y volver a abrir OpenCode es obligatorio para que el nuevo wrapper sea usado.

El timeout de Stitch en `opencode.jsonc` esta configurado en `180000` ms para soportar operaciones de diseño que pueden tardar mas que una consulta MCP simple.

## Si vuelve a fallar

1. Ejecutar `stitch-doctor.ps1`.
2. Si falla autenticacion, ejecutar `npx @_davideast/stitch-mcp init`.
3. Reiniciar OpenCode.
4. Probar `stitch_list_projects` o `stitch_create_project` desde OpenCode.
