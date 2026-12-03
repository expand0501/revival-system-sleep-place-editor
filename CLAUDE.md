# Revival System - Sleep Place Editor (addon) - author: Expand

**Merged into Revival System 1.2.0 (2026-12-03, Expand):** the code lives on in
`mods\revival-system\src\gamedata\scripts\revival_system_editor.script` (MCM tab "Sleep places" with one tab per map).
This addon is obsolete; the notes below stay as the record of the MCM crash rules. GitHub README got the merge
notice and the repository was archived (Expand, 2026-12-03; read-only, its 1.0.0 release stays downloadable).

Addon of `mods\revival-system` (read its `CLAUDE.md` first). Installed as a second mod. All list logic (reading,
writing `<appdata>\revival_system\places.ltx`, export, `locate`) is in the main mod's
`revival_system_places.script` (field `API`, this addon needs >= 1); this addon is only the MCM menu and the teleport.

## Design (Expand, 2026-11-20)
- MCM: own entry (id `revival_system_editor`), not a tab in Revival System's page (that would change every option
  path of the main mod and reset its values; Expand chose the separate entry).
- Tab "Add and share": name input, owner list (auto / none / vanilla factions), "Add sleep place here", export name +
  "Export my list", "Reload lists from files".
- One tab per map that has places (built-in, shared lists, the player's own; maps not in the game hidden), named by
  the game's map name or the player's rename (input + button on each tab). New maps from map mods get a tab when a
  place is added there.
- Per place: title (name, else the nearest smart terrain's name, else the id), a line with map / owner / wake-up
  point, buttons Go there, Set wake-up point here, off/on (built-in) or Delete (player's), Back to default.
- Owners "auto" (Expand): who lives there at the time of the rescue (main mod's carry `scan`).
- Sharing: export = a small mod (DLTX file `mod_revival_system_bases_<name>.ltx`), installed with MO2; players don't
  need the addon to use a shared list. The player's own file wins.

## Technical notes
- **verified** MCM 1.7.1 (both profiles: `109- MCM Mod Configuration Menu - RavenAscendant`): `button` type
  (`functor_ui` is called as `exec(unpack(t), ui)`: only the function survives, it gets just the UI window, so per-button
  data goes in a closure; the caption is the button label, string `ui_mcm_<hint>`),
  `ui_mcm.reload()` rebuilds the tree, `UI_MCM:Reset_last_opt()` redraws the open page, `UI_MCM:GetValue(path,
  opt, v)` returns the unsaved value, an input only caches its text on EDIT_TEXT_COMMIT (so the edit box is
  captured with `ui_hook_functor` and read directly), options with `curr` and no `functor` are never written to
  axr_options by Apply. Apply looks up every unsaved option by path (`GetOption(id).curr`): a vanished input
  would break it, so map tabs stay while the scripts live (`shown_maps`).
- "Go to": `UI_MCM:On_Cancel()` + `exec_console_cmd("main_menu off")` (vanilla uses it), teleport in a time event
  when the game runs again; another map = `ChangeLevel`, finished on the new level from
  `m_data.revival_system_editor_go`.
- Message boxes: MCM's own `message_box` with `message_box_ok` (MCM binds only YES of that box, to discard).
- Never rebuild the MCM page inside a button's own click (0.1.1 crashed in `CUIWindow::OnMouseAction`): changes
  show our message box and the page is rebuilt from its OK (`ui:AddCallback("mb", MESSAGE_BOX_OK_CLICKED, ...)`,
  added once per MCM window, flag `refresh_on_ok`).
- Our MCM page set must never shrink while the scripts live (`shown_maps`; in the main menu the map tabs shown
  in the game stay, without places): MCM never clears `tr_index` and opens the remembered page by index (MCM
  Remembers Last Tab), so a vanished tab crashes in `Callback_Tree` (0.1.3, main menu after leaving a game).
- MCM keeps an entry's tab row (tree level 2) per window: `refresh` drops `ui.tree[2][ROOT]` before
  `Reset_last_opt`, so renamed / new tabs show at once. (Reads MCM's window table; no patching.)
- The heading is `-device().cam_dir:getH()` read while the main menu is open (**inference**: the camera keeps the
  last game view; to be checked in game).

## Version
In `mod.json` (1.0.0; `versionFiles`: readmes, the script, both xml files, `tools/strings.py`).

## Open items
- 0.1.0 tested by Expand: crash on "Rename tab" (functor_ui arguments, fixed in 0.1.1). 0.1.1: crash after "Set
  wake-up point here" (page rebuilt inside the click, fixed in 0.1.2). 0.1.2: crash on the second change (`~=` on two MCM
  windows, luabind objects have no `==`; `rawequal` in 0.1.3). 0.1.3: crash opening MCM in the main menu after
  leaving a game with a map tab remembered (fixed in 0.1.4). 0.1.4 + main 0.5.2 tested by Expand 2026-11-20: no
  crashes. 1.0.0 (2026-12-02) = first public release, code unchanged since 0.1.4.
- GitHub repository: public, `expand0501/revival-system-sleep-place-editor` (Expand, 2026-12-02); created and pushed
  after his in-game OK of 1.0.0.
