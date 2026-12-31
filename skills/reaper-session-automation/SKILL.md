---
name: reaper-session-automation
description: Safely inspect and change open REAPER projects through direct ReaPy/ReaScript Python. Use for REAPER tracks, items, routing, FX chains and plug-in parameters, render settings, short snippet renders, stuck render windows, .rpp files, Waves .xps export or import, and handing a chain from REAPER to SuperRack.
---

# REAPER session automation

In commands, `<skill-dir>` is the folder that holds this file. Replace it with the full path.

This skill operates REAPER. It does not judge how a mix sounds. Once a trustworthy WAV or stem exists, hand it to `mix-render-diagnostics` for measurement and to the engineer for listening.

To compare settings on one isolated WAV without a REAPER project, use the [headless Waves workflow](../../workflows/headless-waves.md) instead.

## Before anything else

1. **Find the right Python.** The resolver checks `REAPER_PYTHON`, then `~/.config/worship-audio/reaper-python.txt`, then the current Python:

   ```powershell
   & "python" "<skill-dir>/scripts/resolve_reaper_python.py" --verify --pretty
   ```

   If it cannot reach the open project, stop and read [REAPER setup](references/reaper-mcp-setup.md). Do not fall back to a REAPER MCP helper for renders or FX changes. A known failure there is `module 'reapy.reascript_api' has no attribute 'EnumProjects'`: use direct ReaPy at once and do not retry the helper.
2. **Inspect the session.** Project path, tracks, solo and mute, FX, media paths, render settings and the current time selection.
3. **Read the reference for the job:**
   - [Render safety](references/reaper-render-safety.md) before any render, time selection or render-window cleanup
   - [REAPER to SuperRack](references/reaper-superrack-transfer.md) before exporting, importing or interpreting Waves state. For the shape of an `.xps` file, use `waves-live-plugin-chains` first

## Rules that always apply

- Treat REAPER as the user's live work. Inspect before changing, and preserve changes that are not yours.
- Record render settings and the time selection before changing them. Restore them afterwards, or clear a selection you created.
- Use explicit start and end seconds. Never rely on "most recent render settings" or a selection you have not read back.
- Verify names and displayed values in REAPER after an important change. A successful API call alone proves nothing.
- Keep renders, projects and exported presets out of the repository.

## Changing FX

1. Work on the real target track by default. Use a disposable track only when the real one fails a control render or the user wants nothing touched, and say why.
2. Open the plug-in's window before changing it, with `TrackFX_Show(track, fx_index, 1)`, so the user can follow. If it cannot be shown, say the change was not visible.
3. Check that the whole track's FX chain is on (`I_FXEN=1`) as well as each plug-in. With it off, every render ignores the plug-ins.
4. Set routine values directly from known mappings and verify the few that matter. Do not search for exact display values on every control.
5. Keep chains serial unless the final host supports the same routing.
6. When a chain is chosen, remove rejected plug-ins from the track. Keep a disabled one only for a stated reason.

For vocals follow [vocal decision authority](../../workflows/mix-lab.md#vocal-decision-authority). For other Waves work ask `waves-live-plugin-chains` for candidates, and try an existing saved chain before inventing a new one.

**What counts as a pass:** a stated audible goal, a deliberate change, a verified render and a short note. Loading plug-ins or cycling defaults is discovery, and is reported as that.

## Rendering

1. State the source: target track, stem, selected item, master mix or disposable track. Match it to the task.
2. If the project has produced a silent render from a good file before, or comes from an import or live capture, refresh the target takes first, as described in render safety.
3. Render a raw control of the same section. Continue only if it is the right length and not silent.
4. For anything under 60 seconds use the helper below or a disposable item. The helper renders the **master mix** only.
5. If the countdown is much longer than the range, cancel. The bounds are wrong.
6. Close the render window at once and confirm the API answers. A render is not finished before that.
7. Verify that the file exists, matches `end - start`, is not silent and does not clip.
8. If two candidates are byte-identical after a deliberate change, stop and check the source, `I_FXEN`, bypass and routing.

```powershell
& "<reaper-python>" "<skill-dir>/scripts/render_time_range.py" "C:\path\candidate.wav" --start 150 --end 180
```

## Waves presets (.xps)

Export from a saved project, or from the open session when it has unsaved changes. Files are numbered in chain order, such as `01 PSE Mono.xps`. Leave only those files in a handoff folder. Add `--manifest` only when a log is wanted.

```powershell
& "<reaper-python>" "<skill-dir>/scripts/export_waves_xps_from_rpp.py" "C:\path\project.rpp" "C:\path\preset-exports\YYYY-MM-DD.N" --skip-track "Drum Bus"
& "<reaper-python>" "<skill-dir>/scripts/export_live_waves_xps.py" --track "Bass" "C:\path\preset-exports\Bass"
```

To import, confirm that the file is a single plug-in preset and not a SuperRack rack chain. Then use the first of these that works:

1. Drag the file onto the plug-in's own window.
2. The plug-in's menu, `Load -> Preset File`.
3. The helper, dry run first. It has mappings for F6, RComp and SSL EV2:

   ```powershell
   & "<reaper-python>" "<skill-dir>/scripts/apply_waves_xps_to_reaper.py" "C:\path\F6 Mono.xps" --track "Bass" --fx-index 0 --dry-run
   & "<reaper-python>" "<skill-dir>/scripts/apply_waves_xps_to_reaper.py" "C:\path\F6 Mono.xps" --track "Bass" --fx-index 0 --method auto
   ```

An import counts only when the displayed values changed. If the API accepts it and they did not, report it as failed and do not repeat the same path. A non-zero exit from the helper is a safety stop.

## Reporting

Give the project, track, final chain, settings changed, render path and any warning. Mark listening as pending until someone has listened. For several passes, one entry each:

```text
Pass 2
Goal: tighter bass support without masking vocal or piano
Change: F6 180 Hz -2.0 dB. RComp 3:1, slower release. Both windows visible
Render: bass_check_02 = 142.500-147.500 s
Checks: duration, not silent, no clipping, window closed, selection restored
Heard: notes separate more clearly, medium confidence (engineer)
Next: gentler leveling before EQ
```
