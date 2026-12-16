[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$Proyecto,
    [string[]]$Destinos,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$origen = $PSScriptRoot

if (-not $Destinos) {
    if ($Proyecto) {
        if (-not (Test-Path -LiteralPath $Proyecto -PathType Container)) { throw "No existe el proyecto: $Proyecto" }
        $Destinos = '.agents', '.claude', '.gemini' | ForEach-Object { Join-Path (Resolve-Path -LiteralPath $Proyecto).ProviderPath "$_\skills" }
    } else {
        $Destinos = "$HOME\.claude\skills", "$HOME\.agents\skills"
    }
}

function Assert-RutaSinEnlaces([string]$ruta) {
    while ($ruta) {
        $item = Get-Item -LiteralPath $ruta -Force -ErrorAction SilentlyContinue
        if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "Ruta con enlace o punto de reanalisis: $ruta"
        }
        $ruta = [IO.Path]::GetDirectoryName($ruta)
    }
}

function Get-Huellas([string]$raiz, [string]$carpeta) {
    foreach ($item in Get-ChildItem -LiteralPath $carpeta -Force) {
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw "Enlace en la skill: $($item.FullName)" }
        $relativa = $item.FullName.Substring($raiz.Length + 1)
        if ($item.PSIsContainer) {
            "D:$relativa"
            Get-Huellas $raiz $item.FullName
        } else {
            $archivo = $item.OpenRead()
            try {
                $sha = [Security.Cryptography.SHA256]::Create()
                try { "F:$relativa=$([BitConverter]::ToString($sha.ComputeHash($archivo)))" }
                finally { $sha.Dispose() }
            } finally { $archivo.Dispose() }
        }
    }
}

$separador = [IO.Path]::DirectorySeparatorChar
foreach ($destino in $Destinos) {
    $base = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($destino)
    Assert-RutaSinEnlaces $base
    $prefijoDestino = $base.TrimEnd($separador) + $separador
    $prefijoOrigen = $origen.TrimEnd($separador) + $separador
    if ($prefijoDestino.StartsWith($prefijoOrigen, 'OrdinalIgnoreCase') -or
        $prefijoOrigen.StartsWith($prefijoDestino, 'OrdinalIgnoreCase')) {
        throw "El destino se superpone con el origen: $base"
    }
    foreach ($skill in Get-ChildItem -LiteralPath $origen -Directory) {
        if (-not (Test-Path -LiteralPath (Join-Path $skill.FullName 'SKILL.md') -PathType Leaf)) { continue }
        Assert-RutaSinEnlaces $skill.FullName
        $ruta = Join-Path $base $skill.Name
        Assert-RutaSinEnlaces $ruta
        $huellas = @(Get-Huellas $skill.FullName $skill.FullName)
        $existe = Test-Path -LiteralPath $ruta
        if ($existe) {
            if (-not (Test-Path -LiteralPath $ruta -PathType Container)) { throw "El destino es un archivo: $ruta" }
            $anteriores = @(Get-Huellas $ruta $ruta)
            if (-not (Compare-Object $huellas $anteriores -CaseSensitive)) { Write-Host "igual    $ruta"; continue }
            if (-not $Force) { Write-Warning "difiere  $ruta (omitida; -Force conserva un respaldo)"; continue }
        }

        $accion = if ($existe) { 'Respaldar la instalacion completa y reemplazarla' } else { 'Instalar skill nueva' }
        if (-not $PSCmdlet.ShouldProcess($ruta, $accion)) { continue }

        # Un directorio por operacion, fuera de las skills que descubren los agentes.
        $resguardos = Join-Path $base '.skill-sync'
        Assert-RutaSinEnlaces $resguardos
        $trabajo = Join-Path $resguardos ([guid]::NewGuid().ToString('N'))
        [IO.Directory]::CreateDirectory($trabajo) | Out-Null
        $copia = Join-Path $trabajo 'nueva'
        $respaldo = Join-Path $trabajo $skill.Name
        if ($skill.Name -eq 'nueva') { $copia = Join-Path $trabajo 'preparada' }
        try {
            Copy-Item -LiteralPath $skill.FullName -Destination $copia -Recurse -Force
            if (Compare-Object $huellas @(Get-Huellas $copia $copia) -CaseSensitive) { throw "Copia incompleta: $copia" }
            if ($existe) {
                [IO.Directory]::Move($ruta, $respaldo)
                Write-Host "respaldo $respaldo"
                if (Compare-Object $anteriores @(Get-Huellas $respaldo $respaldo) -CaseSensitive) { throw "El destino cambio durante la copia." }
            }
            [IO.Directory]::Move($copia, $ruta)
        } catch {
            if ([IO.Directory]::Exists($respaldo) -and -not (Test-Path -LiteralPath $ruta)) {
                [IO.Directory]::Move($respaldo, $ruta)
            }
            throw "Sincronizacion interrumpida en $ruta. Revise $trabajo. $($_.Exception.Message)"
        }
        if (-not $existe) { [IO.Directory]::Delete($trabajo) }
        Write-Host "copiada  $ruta"
    }
}
