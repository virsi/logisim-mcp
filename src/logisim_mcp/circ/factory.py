"""Constructors for fresh Logisim projects.

A blank project Logisim Evolution 5.0.0 will open. The library list matches
a file saved by the 5.0.0 GUI. Numeric ids are file-local.
"""

from __future__ import annotations

from .library import STANDARD_LIBS
from .model import Circuit, Lib, Project


_LEADING_TEXT = (
    "This file is intended to be loaded by Logisim-evolution v5.0.0"
    "(https://github.com/logisim-evolution/)."
)


def _default_mappings_xml(base_lib: str) -> str:
    return (
        "<mappings>"
        f'<tool lib="{base_lib}" map="Button2" name="Poke Tool"/>'
        f'<tool lib="{base_lib}" map="Button3" name="Menu Tool"/>'
        f'<tool lib="{base_lib}" map="Ctrl Button1" name="Menu Tool"/>'
        "</mappings>"
    )


def _default_toolbar_xml(
    *, base_lib: str, wiring_lib: str, gates_lib: str, memory_lib: str
) -> str:
    return (
        "<toolbar>"
        f'<tool lib="{base_lib}" name="Poke Tool"/>'
        f'<tool lib="{base_lib}" name="Edit Tool"/>'
        f'<tool lib="{base_lib}" name="Wiring Tool"/>'
        f'<tool lib="{base_lib}" name="Text Tool"/>'
        f'<tool lib="{base_lib}" name="Image"/>'
        "<sep/>"
        f'<tool lib="{wiring_lib}" name="Pin"><a name="appearance" val="classic"/></tool>'
        f'<tool lib="{wiring_lib}" name="Pin">'
        '<a name="appearance" val="classic"/>'
        '<a name="facing" val="west"/>'
        '<a name="type" val="output"/>'
        "</tool>"
        "<sep/>"
        f'<tool lib="{gates_lib}" name="NOT Gate"/>'
        f'<tool lib="{gates_lib}" name="AND Gate"/>'
        f'<tool lib="{gates_lib}" name="OR Gate"/>'
        f'<tool lib="{gates_lib}" name="XOR Gate"/>'
        f'<tool lib="{gates_lib}" name="NAND Gate"/>'
        f'<tool lib="{gates_lib}" name="NOR Gate"/>'
        "<sep/>"
        f'<tool lib="{memory_lib}" name="D Flip-Flop"/>'
        f'<tool lib="{memory_lib}" name="Register"/>'
        "</toolbar>"
    )


def empty_project(main_circuit: str = "main") -> Project:
    libs = [Lib(id=lib_id, desc=desc) for lib_id, desc in STANDARD_LIBS]
    lib_ids = {lib.desc: lib.id for lib in libs}
    # Logisim's default Pin <tool appearance="classic"> tweak — keep it so
    # newly-created files match what the GUI would save.
    libs[0].tools_raw_xml.append(
        '<tool name="Pin"><a name="appearance" val="classic"/></tool>'
    )
    circuit = Circuit(
        name=main_circuit,
        attrs={
            "circuit": main_circuit,
            "simulationFrequency": "1.0",
        },
    )
    project = Project(
        source="5.0.0",
        version="1.0",
        libs=libs,
        main=main_circuit,
        circuits=[circuit],
        leading_text=_LEADING_TEXT,
        extras_raw_xml=[
            '<options><a name="gateUndefined" val="ignore"/>'
            '<a name="simlimit" val="1000"/>'
            '<a name="simrand" val="0"/></options>',
            _default_mappings_xml(lib_ids["#Base"]),
            _default_toolbar_xml(
                base_lib=lib_ids["#Base"],
                wiring_lib=lib_ids["#Wiring"],
                gates_lib=lib_ids["#Gates"],
                memory_lib=lib_ids["#Memory"],
            ),
        ],
    )
    return project
