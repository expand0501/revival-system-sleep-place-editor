"""Source of the eng / rus string files of Revival System - Sleep Place Editor.

Run from the mod folder:  python -I tools/strings.py
Writes src/gamedata/configs/text/{eng,rus}/ui_st_revival_system_editor.xml (eng ASCII, rus Windows-1251, CRLF).
Edit the strings here, never the generated xml files.
"""
import os
from xml.sax.saxutils import escape

VERSION = "1.0.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = os.path.join(ROOT, "src", "gamedata", "configs", "text")

M = "ui_mcm_revival_system_editor_"
S = "st_revival_system_editor_"
LST = "revival_system_editor_new_faction_lst_"

FACTIONS = {
    "auto": ("Auto: whoever lives there", "Авто: кто там живёт"),
    "none": ("Nobody: a safe spot", "Никто: безопасное место"),
    "stalker": ("Loners", "Одиночки"),
    "dolg": ("Duty", "Долг"),
    "freedom": ("Freedom", "Свобода"),
    "csky": ("Clear Sky", "Чистое Небо"),
    "ecolog": ("Ecologists", "Экологи"),
    "killer": ("Mercenaries", "Наёмники"),
    "army": ("Military", "Военные"),
    "bandit": ("Bandits", "Бандиты"),
    "monolith": ("Monolith", "Монолит"),
    "renegade": ("Renegades", "Ренегаты"),
    "greh": ("Sin", "Грех"),
    "isg": ("UNISG", "УНИСГ"),
}

# id: (english, russian)
STRINGS = {
    "ui_mcm_menu_revival_system_editor": ("Revival System: sleep places", "Система спасения: места сна"),
    M + "new_tab": ("Add and share", "Добавить и поделиться"),
    M + "new_hdr": ("New sleep place", "Новое место сна"),
    M + "new_desc": (
        "Stand where the rescued player should wake up, look the way they should face, type a name, choose who owns "
        "the place and press the button. Each map with sleep places has its own tab, where you can go to a place, set "
        "its wake-up point or remove it. Places are saved at once, for all your playthroughs.",
        "Встаньте там, где спасённый игрок должен очнуться, посмотрите туда, куда он должен смотреть, введите название, "
        "выберите, чьё это место, и нажмите кнопку. У каждой карты с местами сна своя вкладка: там можно перейти к "
        "месту, задать его точку пробуждения или убрать его. Места сохраняются сразу, для всех ваших прохождений."),
    M + "new_name": ("Name", "Название"),
    M + "new_name_desc": (
        "Shown in this menu and in the message after waking up. Empty: \"Sleep place\" with a number.",
        "Показывается в этом меню и в сообщении после пробуждения. Пусто: \"Место сна\" с номером."),
    M + "new_faction": ("Owner", "Владелец"),
    M + "new_faction_desc": (
        "Auto: checked at the time of the rescue, the factions of the squads living within 60 m own the place; if "
        "nobody lives there it counts as a safe spot. A fixed faction: the place is used only while that faction is "
        "not hostile to you and to your rescuer. In every case nobody hostile and no mutants may live there.",
        "Авто: при спасении место принадлежит группировкам отрядов, живущих в радиусе 60 м; если там никто не живёт, "
        "это безопасное место. Конкретная группировка: место используется, только пока она не враждебна вам и вашему "
        "спасателю. В любом случае там не должны жить враги и мутанты."),
    M + "new_add": ("Add sleep place here", "Добавить место сна здесь"),
    M + "new_add_desc": (
        "Adds a sleep place at your position, facing where you look, on this map.",
        "Добавляет место сна в вашей позиции на этой карте, с направлением вашего взгляда."),
    M + "share_hdr": ("Share your list", "Поделиться списком"),
    M + "share_desc": (
        "Your list: %s. Export writes it as a small mod to %s<name>. Zip that folder and share it: others install it "
        "with Mod Organizer like any mod (Revival System is enough, they don't need this addon). A player's own list "
        "always wins over installed lists.",
        "Ваш список: %s. Экспорт записывает его как небольшой мод в %s<имя>. Запакуйте эту папку и поделитесь: "
        "другие ставят её через Mod Organizer как обычный мод (нужна только Система спасения, этот аддон не нужен). "
        "Собственный список игрока всегда важнее установленных."),
    M + "new_export_name": ("Export name", "Имя для экспорта"),
    M + "new_export_name_desc": (
        "Name of the exported mod folder and file. Letters, digits and _ only.",
        "Имя папки и файла экспортированного мода. Только латинские буквы, цифры и _."),
    M + "new_export": ("Export my list", "Экспортировать мой список"),
    M + "new_export_desc": (
        "Writes your sleep places (added, changed, switched off) and your map tab names as a small mod.",
        "Записывает ваши места сна (добавленные, изменённые, выключенные) и ваши названия вкладок карт как небольшой мод."),
    M + "new_reload": ("Reload lists from files", "Перечитать списки из файлов"),
    M + "new_reload_desc": (
        "Reads your list file again, after you edited it by hand or replaced it with someone else's.",
        "Заново читает файл вашего списка, если вы изменили его вручную или заменили чужим."),

    M + "tab_name": ("Tab name", "Название вкладки"),
    M + "tab_name_desc": (
        "How this map's tab is named in this menu. Type the name and press \"Rename tab\". Clear it to get the game's "
        "own name back.",
        "Как вкладка этой карты называется в этом меню. Введите название и нажмите \"Переименовать вкладку\". Сотрите, "
        "чтобы вернуть название из игры."),
    M + "rename": ("Rename tab", "Переименовать вкладку"),
    M + "rename_desc": ("Saves the tab name typed above.", "Сохраняет введённое выше название вкладки."),
    M + "btn_go": ("Go there", "Перейти туда"),
    M + "btn_go_desc": (
        "Closes the menu and teleports you to this place (to its wake-up point if it has one), changing map if needed.",
        "Закрывает меню и переносит вас к этому месту (в его точку пробуждения, если она есть), со сменой карты, если нужно."),
    M + "btn_set": ("Set wake-up point here", "Точка пробуждения здесь"),
    M + "btn_set_desc": (
        "Makes the spot where you stand, and the way you look, this place's wake-up point. You must be on its map.",
        "Делает место, где вы стоите, и направление взгляда точкой пробуждения этого места. Нужно быть на его карте."),
    M + "btn_off": ("Don't use this place", "Не использовать это место"),
    M + "btn_off_desc": ("Rescuers no longer carry anyone here. You can switch it back on.",
                         "Спасатели больше не несут сюда. Можно включить обратно."),
    M + "btn_on": ("Use this place again", "Снова использовать это место"),
    M + "btn_on_desc": ("Rescuers can carry you here again.", "Спасатели снова могут нести вас сюда."),
    M + "btn_delete": ("Delete this place", "Удалить это место"),
    M + "btn_delete_desc": ("Deletes the place you added, at once and without asking.",
                            "Удаляет добавленное вами место, сразу и без вопроса."),
    M + "btn_reset": ("Back to default", "Вернуть по умолчанию"),
    M + "btn_reset_desc": ("Forgets your changes to this built-in place (wake-up point, switched off).",
                           "Забывает ваши изменения этого встроенного места (точка пробуждения, выключение)."),

    S + "missing": ("Revival System 0.5.0 or newer is not installed: this addon needs it.",
                    "Система спасения 0.5.0 или новее не установлена: этот аддон без неё не работает."),
    S + "need_game": ("Load a save to add places or to go to them.",
                      "Загрузите сохранение, чтобы добавлять места или переходить к ним."),
    S + "busy": ("Not now: a rescue is running.", "Не сейчас: идёт спасение."),
    S + "default_name": ("Sleep place %d", "Место сна %d"),
    S + "added": ("Sleep place \"%s\" added on %s.", "Место сна \"%s\" добавлено: %s."),
    S + "point_set": ("Wake-up point set: %.1f, %.1f, %.1f.", "Точка пробуждения задана: %.1f, %.1f, %.1f."),
    S + "wrong_map": ("Go to %s first: the wake-up point must be on the place's map.",
                      "Сначала перейдите на карту %s: точка пробуждения должна быть на карте этого места."),
    S + "not_here": ("This place is not in your game.", "Этого места нет в вашей игре."),
    S + "write_fail": ("Could not write %s.", "Не удалось записать %s."),
    S + "exported": ("Exported to %s", "Экспортировано в %s"),
    S + "saved": ("Saved.", "Сохранено."),
    S + "reloaded": ("Lists read again.", "Списки прочитаны заново."),
    S + "empty": ("No sleep places on this map any more.", "На этой карте больше нет мест сна."),
    S + "map_need_game": ("Load a save to see and edit the sleep places of this map.",
                          "Загрузите сохранение, чтобы увидеть и изменить места сна этой карты."),
    S + "state_off": ("(not used)", "(не используется)"),
    S + "state_changed": ("(changed by you)", "(изменено вами)"),
    S + "row": ("Map: %s.  Owner: %s.  %s", "Карта: %s.  Владелец: %s.  %s"),
    S + "point_exact": ("Wake-up point: %.1f, %.1f, %.1f.", "Точка пробуждения: %.1f, %.1f, %.1f."),
    S + "point_zone": ("No wake-up point yet (sleep zone at %.1f, %.1f, %.1f).",
                       "Точки пробуждения ещё нет (зона сна в %.1f, %.1f, %.1f)."),
}
for k, v in FACTIONS.items():
    STRINGS[LST + k] = v
    STRINGS[S + "f_" + k] = v


def write(lang, name, table):
    idx = 0 if lang == "eng" else 1
    lines = ['<?xml version="1.0" encoding="windows-1251"?>',
             "<!-- Revival System - Sleep Place Editor %s by Expand. Generated by tools/strings.py, do not edit by "
             "hand. -->" % VERSION,
             "<string_table>"]
    for sid, texts in table.items():
        lines.append('\t<string id="%s">' % sid)
        lines.append("\t\t<text>%s</text>" % escape(texts[idx]))
        lines.append("\t</string>")
    lines.append("</string_table>")
    data = "\r\n".join(lines) + "\r\n"
    path = os.path.join(TEXT, lang, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data.encode("ascii" if lang == "eng" else "cp1251"))
    print(os.path.relpath(path, ROOT), len(table))


if __name__ == "__main__":
    for lang in ("eng", "rus"):
        write(lang, "ui_st_revival_system_editor.xml", STRINGS)
