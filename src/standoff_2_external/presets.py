"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Aimbot': 'Standoff 2 entry called Aimbot.',
    'No Recoil': 'Preset No Recoil on the Standoff 2 page.',
    'ESP fjx': 'Preset ESP fjx on the Standoff 2 page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 6wzr-73a9
