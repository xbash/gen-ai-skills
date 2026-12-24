# oracle-dba-admin Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:subagent-driven-development.

**Goal:** dominio `skills/oracle-dba-admin/` para operar y diagnosticar Oracle 19c en producción.

**Architecture:** base, checklist y router comunes; ocho módulos independientes, uno por área, redactados desde el texto de los libros oficiales 19c.

**Tech Stack:** Markdown.

**Spec:** `docs/superpowers/specs/2026-12-24-oracle-dba-admin-design.md`

## Global Constraints

- Redacción propia; no copiar párrafos ni figuras; los PDF y su texto no entran al repositorio.
- UTF-8 sin BOM, LF, newline final, sin espacios finales; español.
- Límite orientativo de 300 líneas por módulo; referencia a libro, capítulo y edición.
- Toda acción que modifica estado: advertencia y rollback, o declarar que no lo hay.
- Marcar licencias: Diagnostics Pack, Tuning Pack, Active Data Guard, RAC, Multitenant.
- Linux como plataforma. Sin commit ni push.

## Review Focus

- Consulta AWR/ASH/ADDM sin marca de Diagnostics Pack.
- Comando destructivo (`DROP`, `RESETLOGS`, `-force`, `SWITCHOVER`) sin advertencia.
- Comando ejecutado en el contenedor, instancia o rol equivocado (CDB/PDB, RAC, standby).
- Sintaxis o nombre de vista inexistente en 19c.
- Rollback declarado que no revierte en realidad.

## Formato de módulo

`# Título` · `## Alcance y cuándo cargar` · `## Antes de actuar` (contexto a confirmar) · una `##` por síntoma o tarea con **Diagnóstico** (solo lectura), **Interpretación**, **Acción**, **Verificación**, **Rollback** · `## Referencias` (libro, edición, capítulos).

## Tareas

### Task 1: comunes
- [ ] Crear `instrucciones_base_oracle.md` y `checklist_cambio_oracle.md`.

### Tasks 2-9: un módulo por área
Archivos: `instalacion_actualizacion_reglas.md`, `administracion_reglas.md`, `respaldo_recuperacion_reglas.md`, `multitenant_reglas.md`, `asm_reglas.md`, `rendimiento_reglas.md`, `data_guard_reglas.md`, `rac_reglas.md`.
- [ ] Redactar cada uno según el formato, desde los libros de su carpeta.
- [ ] Verificar cada vista, paquete y comando citado contra el texto de origen.

### Task 10: router y remisiones
- [ ] Crear `README.md` (tabla síntoma o tarea → módulo).
- [ ] Añadir el dominio en `README.md` del repositorio y la remisión en `skills/operaciones-tecnologia/bases_datos_operacion_reglas.md`.

### Task 11: verificación
- [ ] Script: identificadores (`V$`, `DBA_`, `CDB_`, `DBMS_`) presentes en las fuentes; límite de líneas; CRLF; enlaces.
- [ ] Revisión independiente (agente `revisor`) sobre los Review Focus y muestreo de sintaxis.
