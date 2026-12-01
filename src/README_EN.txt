Revival System - Sleep Place Editor 1.0.0 by Expand
===================================================

An addon for Revival System by Expand (1.0.0 or newer): edit the sleep places your rescuers
carry you to, and share your list with other players.

Where: MCM > "Revival System: sleep places" (load a save first).
- "Add and share" tab:
  - New sleep place: stand where a rescued player should wake up, look the way they should face, type a name,
    choose the owner and press "Add sleep place here".
    Owner "Auto: whoever lives there" = checked at the time of the rescue: the factions of the squads living
    within 60 m own the place; nobody living there = a safe spot. Or a fixed faction, or "Nobody" (a safe spot).
    Revival System never uses a place where someone hostile to you or to your rescuer lives, or mutants.
  - Share your list: "Export my list" writes your list as a small mod to <appdata>\revival_system\export\<name>.
    Zip that folder and share it; other players install it with Mod Organizer like any mod. They need Revival
    System, not this addon. A player's own list always wins over installed lists.
  - "Reload lists from files": reads your list file again (after editing or replacing it by hand).
- One tab per map that has sleep places (the game's 24 sleep spots, installed lists and your own places; maps
  that are not in your game are hidden). New maps from map mods get a tab as soon as a place is added there.
  - "Tab name" + "Rename tab": your own name for the tab (clear it to get the game's name back).
  - For each place: name, map, owner and wake-up point, and the buttons
    "Go there" (closes the menu and teleports you, changing map if needed),
    "Set wake-up point here" (your position and view direction; you must be on the place's map),
    "Don't use this place" / "Use this place again" (built-in places) or "Delete this place" (yours, no question),
    "Back to default" (forget your changes to a built-in place).
Everything is saved at once to <appdata>\revival_system\places.ltx, the same for all your playthroughs.
With Mod Organizer the file can end up in MO2's "overwrite" folder.

Requirements: Revival System by Expand 1.0.0 or newer, MCM.
Install with Mod Organizer 2, anywhere in the load order. Can be added to or removed from a running game
(your list file stays and Revival System keeps using it).

History:
1.0.0 - first public release (no changes since 0.1.4).
0.1.4 - fix: crash when opening MCM in the main menu after leaving a game while a map tab of the editor was the last MCM page shown (with "MCM Remembers Last Tab"); renamed tabs and new maps now show right after OK.
0.1.3 - fix: crash on the second "Set wake-up point here" (or any second change in the same menu).
0.1.2 - fix: crash after "Set wake-up point here" (and after the other buttons that change the list); the list updates when you press OK in the message.
0.1.1 - fix: crash on "Rename tab"; "Go there", "Set wake-up point here" and the other place buttons did not work either.
0.1.0 - first test build: add places, go to places, wake-up points, map tab names, export, reload.
