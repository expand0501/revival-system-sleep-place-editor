# Changelog - Revival System - Sleep Place Editor by Expand

- 1.0.0: First public release (Expand's OK, 2026-12-02). No code changes since 0.1.4 (tested by Expand with
  Revival System 0.5.2: no crashes). Readmes: "test build" note removed, requirement now Revival System 1.0.0 or newer
  (any version with the places API 1 works).

- 0.1.4: Fix: Lua error in `ui_mcm.script` `Callback_Tree` ("attempt to index a nil value") when MCM was opened in
  the main menu after leaving a game (Expand's report "crash when trying to start new game"; profile
  `v31.1 - radiation rework`, with MCM_Remembers_Last_Tab_v1.2). **verified** in `xray_admin.log`: "Disconnect /
  Destroying level", then the main menu rebuilt MCM's tree with our entry holding only "Add and share" (no game ->
  no map tabs), and `Open_to("revival_system_editor/m_l07_military")` (the remembered page) went to tab index 3 of a
  row with one tab. **verified** in `ui_mcm.script`: `tr_index` (page path -> index) is never cleared, and leaving
  a game keeps the Lua state (only a new game / save load restarts it, `restart_all` in `CALifeSimulator`). Now the
  map tabs already shown stay in the main menu (name + rename, a "load a save" line instead of the places), so our
  page set never shrinks while the scripts live.
  Also: MCM builds an entry's tab row once per window and never rebuilds it (`Register_Tree`, levels 2+), so after a
  change the old tabs stayed (a renamed tab kept its name, a new map got no tab, old rows behind the other tabs until
  MCM was reopened). The refresh after OK now drops our cached row (`ui.tree[2][ROOT]`, hidden and removed, as MCM
  does for its top level) before reopening the page.

- 0.1.3: Fix: crash on the second "Set wake-up point here" (Expand's test of 0.1.2; `No such operator [__eq]
  defined in class [UI_MCM]` in `msg`). **verified** `hooked_ui ~= ui` compared two MCM windows, engine (luabind)
  objects without an `==` operator: a Lua error once a window was stored, i.e. on every second change. Now
  `rawequal`. Use with Revival System 0.5.2.

- 0.1.2: Fix: crash after "Set wake-up point here" (Expand's test of 0.1.1; access violation in
  `CUIWindow::OnMouseAction` right after the click; the point itself was saved). The button rebuilt the MCM page
  (`ui_mcm.reload()` + `Reset_last_opt()`) inside its own click, which destroys the clicked button while the engine
  still walks its window list (**inference**, strong: the save happened, the crash is in the child-window loop of
  that click). Add / Set / off-on / Delete / Back to default / Rename / Reload now show a message box and rebuild
  the page when the player presses OK, like MCM's own "discard changes?" box (YES -> `Reset_opt`). Closing the box
  with Esc leaves the page as it was until it is opened again (the change is saved either way).

- 0.1.1: Fix: the game crashed on "Rename tab" (Expand's first test; log: `No such operator [__concat] defined in class
  [UI_MCM]` in `revival_system_places.write_list` from `set_map_name`). **verified** MCM calls a button as
  `exec(unpack(v.functor_ui), self)`, which keeps only the table's first value, so the map name / place id given as
  extra `functor_ui` entries never arrived and the MCM window was passed in their place: Rename stored the window as
  the map name, and Go there / Set wake-up point / off-on / Back to default got the window as the place id. Every
  button now gets its data from a closure. Use with Revival System 0.5.1 (safe saving of the list).

- 0.1.0: First test build (Expand's design, 2026-11-20). Own MCM entry "Revival System: sleep places" (Expand chose
  it over a tab inside Revival System's page, which would have reset its MCM values): "Add and share" tab (new place
  at your position with name + owner, export as a small mod, reload) and one tab per map with places (tab rename,
  per place: go there, set wake-up point, switch off / on or delete, back to default). Needs Revival System 0.5.0
  (`revival_system_places` API 1).
