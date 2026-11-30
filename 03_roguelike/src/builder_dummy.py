def business_abstract() -> list[str]:
    return [
        "THE CAVERNS OF DICE",
        "",
        "A dragon has stolen the Golden Die, the artefact of the dicesmiths,",
        "and hidden it in the deepest cavern.",
        "Descend, fight, loot, and bring it back to the surface.",
        "",
        "Keys: w/x/a/d move (arrow keys too), q/e/y/c or numpad 7/9/1/3",
        "diagonal, . rest, > descend, < ascend, , pick up, i inventory,",
        "t wield, W wear, p quaff, r read, z zap, s save, Q quit, ? help",
    ]


def helper_arolla(data: int) -> str:
    common = {
        1: "You enter the Caverns of Dice.",
        2: "The air grows cold and damp.",
        3: "Something big snores in the dark...",
        4: "The stench of dragon approaches.",
        5: "The deepest hall. The Golden Die glitters on its pedestal.",
    }
    return common.get(data, f"Depth {data}.")


DUMMY_KEYS = (
    "+------------------------------------------------------------------+",
    "| key bindings                                                     |",
    "| move: [w][x][a][d] or arrows   diag: [q][e][y][c] or [7][9][1][3]|",
    "| [.] rest  [>][<] stairs  [,] pick up  [i] inventory  [?] help    |",
    "| [t] wield  [W] wear  [p] quaff  [r] read  [z] zap  [s] save  [Q] |",
    "+------------------------------------------------------------------+",
)


def impl_common(data: str) -> str:
    common = {
        "dragon": "The dragon awakens and roars!",
        "amulet": "You take the Golden Die! Now get out alive!",
        "win": "You emerge from the caverns with the Golden Die. You win!",
        "death": "You die in the dark... Game over.",
    }
    return common.get(data, "")
